"""Level 4 part A: an agent loop on the raw Messages API, plus a deterministic guard.

Run it live (needs ANTHROPIC_API_KEY and CLAUDE_MODEL; a few cents):
    uv run python -m support_desk.agent "I'm ada@example.com. Please refund ORD-1001, the shoes are too small."
"""

from __future__ import annotations

import asyncio
import json
import os
import sys

from mcp import Client

from support_desk import server

SYSTEM_PROMPT = """You are the support assistant of Trailhead Outfitters.
Verify the customer with find_customer before anything else.
Follow the refund policy below. When a refund is not allowed, explain why in one sentence.
Handle every request in the message, then reply with one short summary.

""" + server.REFUND_POLICY

AUTO_REFUND_LIMIT = 200.0


def to_claude_tools(mcp_tools) -> list[dict]:
    """MCP tool definitions -> the `tools` parameter of messages.create."""
    return [{"name": t.name, "description": t.description or "", "input_schema": t.input_schema} for t in mcp_tools]


def blocked(category: str, message: str) -> dict:
    """The payload Guard.check returns to block a call (same shape as the server's errors)."""
    return {"errorCategory": category, "isRetryable": False, "message": message}


async def call_tool(tools: Client, name: str, args: dict) -> tuple[str, bool]:
    """Call an MCP tool. Returns (text, is_error)."""
    result = await tools.call_tool(name, args)
    return "".join(c.text for c in result.content if c.type == "text"), bool(result.is_error)


class Guard:
    """Rules that hold whatever the model decides. A prompt is a request; this is enforcement.
    Same idea as a PreToolUse hook in Claude Code or the Agent SDK."""

    def __init__(self, refund_limit: float = AUTO_REFUND_LIMIT):
        self.refund_limit = refund_limit
        self.customer_id: str | None = None
        self.order_ids: set[str] = set()

    def check(self, name: str, args: dict) -> dict | None:
        """Run before every tool call. Return None to allow it, or blocked(...) to stop it.

        TODO (Level 4). For issue_refund only:
        - no verified customer yet               -> blocked("permission", ...) asking to call find_customer first
        - order not in that customer's order_ids -> blocked("permission", ...)
        - amount > refund_limit                  -> blocked("permission", ...) telling Claude to call escalate_to_human
        """
        if name != "issue_refund":
            return None
        if self.customer_id is None:
            return blocked("permission", "Verify the customer with find_customer before any refund.")
        if args.get("order_id") not in self.order_ids:
            return blocked("permission", f"{args.get('order_id')} is not an order of the verified customer.")
        if float(args.get("amount", 0)) > self.refund_limit:
            return blocked("permission", f"Refunds above {self.refund_limit:.2f} need a human: "
                                         "call escalate_to_human with a summary of the case.")
        return None

    def observe(self, name: str, args: dict, result: dict) -> None:
        """Run after every successful tool call, with its JSON result.

        TODO (Level 4): when find_customer succeeds, remember customer_id and order_ids.
        """
        if name == "find_customer":
            self.customer_id = result["customer_id"]
            self.order_ids = set(result["order_ids"])


async def run_agent(client, tools: Client, user_message: str, model: str,
                    max_turns: int = 8, guard: Guard | None = None) -> str:
    """Loop until Claude stops asking for tools, then return its final text.

    TODO (Level 4):
    - use a fresh Guard() when guard is None
    - list the MCP tools once and pass them as `tools=` (see to_claude_tools)
    - keep calling client.messages.create(...) while stop_reason == "tool_use"
    - append Claude's reply (role "assistant") to the history, unchanged
    - run every tool_use block: guard.check first, call_tool if allowed, guard.observe on success
    - send ALL tool results of that turn in ONE user message, each with its tool_use_id
      and is_error=True when the call failed or was blocked
    - max_turns caps the number of calls to Claude: raise RuntimeError when it is reached
    """
    guard = guard if guard is not None else Guard()
    claude_tools = to_claude_tools((await tools.list_tools()).tools)
    messages: list[dict] = [{"role": "user", "content": user_message}]
    for _ in range(max_turns):
        response = await client.messages.create(
            model=model, max_tokens=1024, system=SYSTEM_PROMPT, tools=claude_tools, messages=messages)
        messages.append({"role": "assistant", "content": response.content})
        if response.stop_reason != "tool_use":
            return "".join(block.text for block in response.content if block.type == "text")
        results = []
        for block in response.content:
            if block.type != "tool_use":
                continue
            denial = guard.check(block.name, block.input)
            if denial is not None:
                content, is_error = json.dumps(denial), True
            else:
                content, is_error = await call_tool(tools, block.name, block.input)
                if not is_error:
                    guard.observe(block.name, block.input, json.loads(content))
            results.append({"type": "tool_result", "tool_use_id": block.id, "content": content, "is_error": is_error})
        messages.append({"role": "user", "content": results})
    raise RuntimeError(f"Claude still wanted tools after {max_turns} turns.")


async def _main(text: str) -> None:
    import anthropic

    model = os.environ.get("CLAUDE_MODEL") or sys.exit("Set CLAUDE_MODEL to a model ID (see the models overview page).")
    async with Client(server.mcp) as tools:
        print(await run_agent(anthropic.AsyncAnthropic(), tools, text, model))


if __name__ == "__main__":
    asyncio.run(_main(" ".join(sys.argv[1:]) or "Hi, I'm ada@example.com. Where is my headlamp?"))
