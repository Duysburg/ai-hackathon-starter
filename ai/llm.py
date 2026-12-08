"""One LLM entry point for the whole team: ask(prompt) -> str.

Provider via LLM_PROVIDER (openai | anthropic), model via LLM_MODEL, keys from .env.
Every call is traced in Langfuse when LANGFUSE_SECRET_KEY is set; otherwise tracing is off.
"""

import os

from dotenv import load_dotenv

load_dotenv()

PROVIDER = os.getenv("LLM_PROVIDER", "openai")
DEFAULT_MODELS = {"anthropic": "claude-opus-5-5"}
# Claude models that accept server-side refusal fallbacks ("default" routing).
CLAUDE_FALLBACK_MODELS = {"claude-opus-5-5", "claude-sonnet-5-5", "claude-fable-5-2"}

if os.getenv("LANGFUSE_SECRET_KEY"):
    from langfuse import observe
else:

    def observe(**_kwargs):
        return lambda fn: fn


def _model() -> str:
    model = os.getenv("LLM_MODEL") or DEFAULT_MODELS.get(PROVIDER)
    if not model:
        raise RuntimeError(f"Set LLM_MODEL in .env (no default for provider '{PROVIDER}').")
    return model


@observe(as_type="generation")
def ask(prompt: str, system: str | None = None) -> str:
    """Send one prompt, return the text answer."""
    if PROVIDER == "openai":
        return _ask_openai(prompt, system)
    if PROVIDER == "anthropic":
        return _ask_anthropic(prompt, system)
    raise RuntimeError(f"Unknown LLM_PROVIDER '{PROVIDER}' (use openai or anthropic).")


def _ask_openai(prompt: str, system: str | None) -> str:
    from openai import OpenAI

    kwargs = {"instructions": system} if system else {}
    response = OpenAI().responses.create(model=_model(), input=prompt, **kwargs)
    return response.output_text


def _ask_anthropic(prompt: str, system: str | None) -> str:
    import anthropic

    model = _model()
    kwargs = {"system": system} if system else {}
    if model in CLAUDE_FALLBACK_MODELS:
        # On a policy decline the API re-runs the request on a fallback model in the same call.
        kwargs |= {"betas": ["server-side-fallback-2026-07-01"], "fallbacks": "default"}
    response = anthropic.Anthropic().beta.messages.create(
        model=model,
        max_tokens=16000,
        messages=[{"role": "user", "content": prompt}],
        **kwargs,
    )
    if response.stop_reason == "refusal":
        category = response.stop_details.category if response.stop_details else None
        raise RuntimeError(f"Claude declined the request (category: {category}).")
    return "".join(block.text for block in response.content if block.type == "text")
