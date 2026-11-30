# Labs

Starter kits for the [Mentoring Path](../MentoringPath/README.md). The plumbing is provided: you write the parts the
exams ask about.

| Where | Level | You write |
|---|---|---|
| `hello.py` | 0–1 | `cost_usd`: the price of a call, from its `usage` |
| `extraction/extract.py` | 2 | a forced tool call, a validate-retry loop, batch requests, semantic checks |
| `support_desk/server.py` | 3 | a tool description that guides Claude, a structured error, an escalation tool |
| `support_desk/agent.py` | 4A | the agent loop on the raw Messages API, and a guard that enforces the refund policy |
| `research/coordinator.py` | 4B | a coordinator and two subagents with the Claude Agent SDK, merging conflicting findings |
| `../.claude/`, `../.mcp.json` | 5 | Claude Code configuration for this repo: a rule, a skill, a hook, an MCP server |
| `evals/run.py`, `data/invoices.jsonl` | 6 | accuracy per segment, a fabricated-value check, new eval cases |

Provided: fake data in `data/`, the MCP server, the invoice schema, and `fakes.py`, a scripted stand-in for the
Anthropic client so tests run offline, deterministic and free.

## Run the tests

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then:

```shell
cd labs
uv run pytest                          # the provided parts: must be green
uv run pytest -m exercise -k level2    # "done" for one level: red until you finish it
uv run pytest -m exercise              # every level
```

The first run creates `.venv` with Python 3.12+ and the locked dependencies.
Level 4B live runs also need the Claude Agent SDK, a big download because it bundles Claude Code:
`uv sync --group agents`. Its tests do not need it.

## Live runs (optional, cost money)

Tests never call Claude. To try your code for real, set a key and a model ID from the
[models overview](https://platform.claude.com/docs/en/about-claude/models/overview):

```shell
# PowerShell. On macOS/Linux: export ANTHROPIC_API_KEY=... CLAUDE_MODEL=...
$env:ANTHROPIC_API_KEY = "<your key>"
$env:CLAUDE_MODEL = "<model id>"

uv run python hello.py <model-id> <model-id>                  # Levels 0-1: compare models
uv run python -m extraction.extract inv-004                   # Level 2: one document
uv run python -m support_desk.agent "I'm ada@example.com. Please refund ORD-1001, the shoes are too small."
uv run --group agents python -m research.coordinator          # Level 4B
uv run python -m evals.run                                    # Level 6: the whole eval set
```

Level 2 forces a tool call, which some newer models reject with a 400. Pick a model that accepts it (see
[forcing tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#forcing-tool-use)), or
do the stretch step of Level 2.

A run costs cents with a small model. Keep keys in environment variables, never in code: `.env` files are git-ignored.

## Explore the MCP server

```shell
uv run python -m support_desk.server                                      # stdio: waits for a client
npx @modelcontextprotocol/inspector uv run python -m support_desk.server  # browse and call tools (needs Node.js)
```

Set `PAYMENTS_DOWN=1` to make `issue_refund` fail with a retryable error.
The labs use the MCP Python SDK v2 (`MCPServer`). The MCP course shows v1 (`FastMCP`): see the
[migration guide](https://py.sdk.modelcontextprotocol.io/v2/migration/).

## Stuck?

Read the failing test first: it says what is missing. Then compare with the `solutions` branch:

```shell
git diff main origin/solutions -- labs/extraction/extract.py
```
