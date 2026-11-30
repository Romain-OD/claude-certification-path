# Claude Certification Path

A hands-on mentoring path to the two Claude Foundations certifications,
**Claude Certified Developer – Foundations (CCDV-F)** and **Claude Certified Architect – Foundations (CCAR-F)**,
built on top of the official [Claude Developer](https://anthropic-partners.skilljar.com/path/claude-developer) and
[Claude Architect](https://anthropic-partners.skilljar.com/path/claude-architect) learning paths.

> The courses teach the concepts. The exams test judgment: which tool, which model, which guardrail, and why.
> Judgment comes from building, breaking and fixing things. That is what this repo is for.

## How to use this repo

1. Clone it and make the labs green: `cd labs`, then `uv run pytest`.
2. Walk the [Mentoring Path](MentoringPath/README.md). Levels 0–6 are shared, then pick your exam track.
3. Every level links the official courses, lists the rules of thumb the exams reward, ends with an exercise in
   [labs](labs/README.md) and a few original practice questions.
4. Finish with your track page: blueprint map, mock questions, capstone and readiness gate.

## Map

| Section | What's inside |
|---|---|
| [Mentoring Path](MentoringPath/README.md) | 7 shared levels, a Developer track and an Architect track, self-assessment, mentoring tips |
| [labs](labs/README.md) | Python starter kits: extraction, MCP server, agent loop, multi-agent research, evals. Offline tests |
| [Resources](Resources/README.md) | Official courses, docs, research articles and SDKs |

## Which certification?

| | Developer (CCDV-F) | Architect (CCAR-F) |
|---|---|---|
| For | engineers who build and ship Claude applications | solution architects who design them and own the tradeoffs |
| Learning path | [Claude Developer](https://anthropic-partners.skilljar.com/path/claude-developer) | [Claude Architect](https://anthropic-partners.skilljar.com/path/claude-architect) |
| Exam | 53 items, 120 minutes | 60 items in 4 scenarios, 120 minutes |
| Heaviest domain | Applications and Integration (33.1%) | Agentic Architecture and Orchestration (27%) |
| Track page | [Level 7](MentoringPath/07-developer-track.md) | [Level 8](MentoringPath/08-architect-track.md) |

Both exams: multiple-choice and multiple-response items, a scaled passing score of 720 out of 1,000, $125, valid
12 months (exam guides v1.0). Always check the current guide on the exam page.

## Prerequisites

- Python 3.12+ and [uv](https://docs.astral.sh/uv/getting-started/installation/) (uv can install Python for you)
- [Claude Code](https://code.claude.com/docs/en/quickstart) from Level 5
- An [API key](https://platform.claude.com/docs/en/get-api-key) for optional live runs only: every test runs offline, for free
- A Claude Partner Network account for the partner learning paths and the exams. No account? Most courses have a free
  twin on [Anthropic Academy](https://anthropic.skilljar.com/) (see [Resources](Resources/README.md))

```shell
cd labs
uv run pytest   # must be green before you start any exercise
```

## Ground rules

- No live exam content, ever. The exams are under NDA. Every practice question here is original.
- Official sources win. If this repo and the docs disagree, trust the docs and open an issue.
- Community study guide: not affiliated with or endorsed by Anthropic.

## License

[MIT](LICENSE)
