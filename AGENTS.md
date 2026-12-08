# Agent instructions (Codex, Claude Code, any agent)

Read this first. Then read `PROGRESS.md` (state) and `TASKS.md` (board).

## The project
- **Challenge:** _(fill in at kickoff: partner + problem statement, link)_
- **Our pitch in one sentence:** _(fill in)_
- **Stack:** _(fill in: language, framework, model, hosting)_
- **Demo deadline:** _(fill in, hard)_. Everything serves a working demo.
- **LLM calls:** always through `ai/llm.py` → `ask()`. Do not create SDK clients elsewhere, so provider switch and Langfuse tracing stay in one place.

## How we work
1. **Pick a task** from `TASKS.md` → Next. Move it to Doing with your owner tag (`@name` or `@agent-name`). One task per person or agent at a time.
2. **Small commits, push often.** Pull before you edit `TASKS.md` or `PROGRESS.md`. Edit only your own task lines, so merges stay trivial.
3. **Done = runs on main + demoable.** Move the task to Done with the time. Add one line to `PROGRESS.md` → Log if it changes what the team should know.
4. **Blocked > 20 min?** Move the task to Blocked with the reason and tell the team. Do not silently rabbit-hole.
5. **Decisions** (stack, scope cuts, API choices) go to `PROGRESS.md` → Decisions, one line with the why.

## Rules for agents
- Stay inside the task you were given. Do not refactor unrelated code.
- Prefer the simplest thing that makes the demo work. No speculative abstractions.
- Secrets only in `.env` (see `.env.example`). Never commit keys, never print them.
- When you finish, report: what changed, how to run it, what is not done.
