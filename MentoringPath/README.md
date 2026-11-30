# Mentoring Path

Seven shared levels, then one track per exam. One level a week is a good pace; levels 2 and 4 may take two.
Don't move on until the level's exercise tests are green and you can answer "Check yourself" without looking.

| Level | Theme | You can... |
|---|---|---|
| [0 — Setup](00-setup.md) | Access, exam guide, labs | run the labs and read an API response |
| [1 — How Claude works](01-how-claude-works.md) | Tokens, context, models, cost | pick a model with numbers, not vibes |
| [2 — API & structured output](02-api-and-structured-output.md) | Messages API, prompting, schemas, batches | get valid JSON out of messy documents, every time |
| [3 — Tools & MCP](03-tools-and-mcp.md) | Tool design, errors, MCP servers | write tools Claude picks correctly and recovers from |
| [4 — Agents](04-agents.md) | Agent loop, hooks, escalation, subagents | build agents that cannot break the rules |
| [5 — Claude Code](05-claude-code.md) | CLAUDE.md, rules, skills, hooks, MCP, CI | configure Claude Code for a team |
| [6 — Production](06-production.md) | Evals, security, context, reliability | prove quality per segment and contain prompt injection |
| [7 — Developer track](07-developer-track.md) | CCDV-F | map the blueprint, mock exam, capstone, book the exam |
| [8 — Architect track](08-architect-track.md) | CCAR-F | scenario drills, mock exam, capstone, book the exam |

Course links point to the Developer path. The Architect path has the same courses under `/path/claude-architect/`.

## Pick your track

- You write the code and ship it → [Developer](07-developer-track.md). Heaviest: applications and integration,
  model selection, agents.
- You design the system and own the tradeoffs → [Architect](08-architect-track.md). Heaviest: agentic
  architecture, Claude Code configuration, prompts and structured output.
- Both? Levels 0–6 cover most of both blueprints. Take the exam closest to your job first, the other one soon after.

## Self-assessment

Score yourself 0 (never done it), 1 (with the docs open), 2 (could teach it):

- [ ] I can estimate the cost of a call from its `usage`, cache and batch discounts included.
- [ ] I choose a model tier from measured quality, latency and cost on my own cases.
- [ ] I get schema-valid JSON every time, and I know what schema validation cannot catch.
- [ ] I write tool descriptions and error payloads that let Claude choose well and recover.
- [ ] I can write an agent loop by hand, and I know which rules belong in a hook rather than a prompt.
- [ ] I can split work between a coordinator and subagents and say what context each one gets.
- [ ] I configure Claude Code for a team: CLAUDE.md, rules, skills, hooks, permissions, MCP, CI.
- [ ] I measure quality per segment and treat every retrieved text as untrusted.
- [ ] I know when an agent must stop and hand over to a human, and what the human receives.

Under 9/18 → do every level in order. 9–14 → skim the levels you scored 2 on but do every exercise.
15+ → go to your track page and take the mock set first, then fill the gaps.

## Ground rules for every exercise

1. Start from a clean tree: `git status` empty, and `uv run pytest` green in `labs/`.
2. Branch per exercise: `git switch -c ex/<level>-<name>`.
3. Done means the level's tests are green: `uv run pytest -m exercise -k level<N>`.
4. Then `git diff main` and explain every change out loud. If you can't explain it, you don't own it yet.
5. Live runs are optional. Tests use a scripted client and cost nothing.

## Mentoring someone

- Meet weekly for 45 minutes. They demo green tests and `git diff main`; you ask "why this and not...?" three times.
- Use "Check yourself" as a conversation, not a quiz: make them say why each wrong option is wrong.
- Make them break things on purpose: a vague tool description, a missing `tool_use_id`, a rule kept only in the
  prompt. Watch which test catches it, or why none does.
- Gate the exam on the readiness checklist of their track page, not on a date.
- Never share or ask for live exam questions.
