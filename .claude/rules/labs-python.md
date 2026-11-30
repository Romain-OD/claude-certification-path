---
paths:
  - "labs/**/*.py"
---

# Lab code

- Model IDs come from `CLAUDE_MODEL` or the caller. Never hard-code one.
- Tests stay offline: use `fakes.FakeClient` or `fakes.FakeAsyncClient`, never a real API key.
- MCP tools never raise: return `tool_error(category, message, retryable)` so Claude can act on the failure.
- `fakes.py` and `extraction/schema.py` are the contract between labs and tests. Change them only when a level asks.
- Before saying a level is done, run `uv run pytest -q` from `labs/`.
