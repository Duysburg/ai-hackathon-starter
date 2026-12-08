# AI hackathon starter

A starting point for a short team hackathon:
- **Coordination as Markdown:** a shared state file and a task board that humans and coding agents both read.
- **One LLM entry point:** `ask(prompt)`. It works with OpenAI or Claude and is traced in Langfuse.
- **Secret protection:** keys stay out of the repo.

It does not contain product code. The team chooses the product at kickoff.

| File | Purpose |
|---|---|
| `AGENTS.md` | Project context and working rules. Codex and Cursor read it directly. `CLAUDE.md` imports it for Claude Code. |
| `PROGRESS.md` | Team state: status, timeline, decisions, log, demo checklist. |
| `TASKS.md` | Kanban board: Doing / Next / Blocked / Done, with priorities and owners. |
| `ai/llm.py` | `ask(prompt, system=None) -> str`. Set the provider with `LLM_PROVIDER` (`openai` or `anthropic`) and the model with `LLM_MODEL`. |
| `smoke.py` | Makes one call through `ask()` to check keys, provider and tracing. |
| `.env.example` | Names of all keys. Copy it to `.env`. Never commit `.env`. |

## Setup (5 min, needs [uv](https://docs.astral.sh/uv/))
```bash
uv sync
cp .env.example .env              # fill in keys + LLM_MODEL
uv run smoke.py                   # expect: [openai] ok
uvx pre-commit install            # optional: gitleaks + ruff on every commit
```

```python
from ai.llm import ask
answer = ask("Summarize this ticket: ...", system="You are a terse support engineer.")
```

**Langfuse:** Set `LANGFUSE_PUBLIC_KEY` and `LANGFUSE_SECRET_KEY` to trace every `ask()` call. Leave them empty to turn tracing off.
**Claude:** The default model is `claude-opus-5-5`. If Claude declines a request for policy reasons, a server-side fallback re-runs it on another model.

## Secrets
- Keep keys only in `.env`. Use one key per person, each with a spending limit set by its provider.
- GitHub push protection blocks pushes that contain known key formats. It works for everyone, with no install.
- The gitleaks pre-commit hook catches a key before the commit.

## Use it
1. Create a new repo from this template with "Use this template".
2. At kickoff, fill the blanks in `AGENTS.md` → The project and add the first tasks to `TASKS.md`.
3. Give each agent the repo with this prompt: "Read AGENTS.md, take task T##."

_Before submission, replace this README with the project README._
