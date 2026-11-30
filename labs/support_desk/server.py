"""Trailhead Outfitters support desk, exposed as an MCP server (Python MCP SDK v2).

    uv run python -m support_desk.server                                    # stdio server
    npx @modelcontextprotocol/inspector uv run python -m support_desk.server

Provided. Level 3 asks you to fix `get_order` and to add `escalate_to_human`.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from mcp.server.mcpserver import MCPServer
from mcp.types import CallToolResult, TextContent

STORE_PATH = Path(__file__).resolve().parents[1] / "data" / "store.json"
PAYMENTS_DOWN = os.environ.get("PAYMENTS_DOWN") == "1"

REFUND_POLICY = """\
Trailhead Outfitters refund policy
- Only delivered orders can be refunded, and only once.
- A refund cannot exceed the order total.
- The assistant may refund up to 200.00 on its own. Above that, it escalates to a human.
"""

mcp = MCPServer("support-desk")
store: dict = {}


def reset_store() -> None:
    """Reload the fake database from data/store.json. Nothing is ever written back to disk."""
    store.clear()
    store.update(json.loads(STORE_PATH.read_text(encoding="utf-8")))


reset_store()


def tool_error(category: str, message: str, retryable: bool = False) -> CallToolResult:
    """An error Claude can act on.

    category: validation (fix the input) | business (policy says no: explain it)
              | permission (not allowed: escalate) | transient (retry later)
    """
    payload = {"errorCategory": category, "isRetryable": retryable, "message": message}
    return CallToolResult(content=[TextContent(type="text", text=json.dumps(payload))], is_error=True)


def _order(order_id: str) -> dict | None:
    return next((o for o in store["orders"] if o["id"] == order_id), None)


@mcp.tool()
def find_customer(email: str):
    """Find a customer by email address. Call this first: refunds need the customer_id it returns.
    Exact, case-insensitive match on the whole address. Returns {customer_id, name, email, order_ids}.
    An unknown email gives a validation error; ask the user to check it, never guess another address."""
    for customer in store["customers"]:
        if customer["email"].lower() == email.strip().lower():
            order_ids = [o["id"] for o in store["orders"] if o["customer_id"] == customer["id"]]
            return {"customer_id": customer["id"], "name": customer["name"], "email": customer["email"], "order_ids": order_ids}
    return tool_error("validation", f"No customer with email {email!r}. Ask the user to check the address.")


@mcp.tool()
def get_order(order_id: str):
    """Gets an order."""
    # Level 3: deliberately weak. The description tells Claude nothing about the id format or the
    # result, and an unknown id raises, which reaches Claude as a generic error it cannot act on.
    return next(o for o in store["orders"] if o["id"] == order_id)


@mcp.tool()
def issue_refund(order_id: str, amount: float, reason: str):
    """Refund a delivered order, fully or partly. Only after find_customer has confirmed the customer
    and the order is in their order_ids. order_id looks like 'ORD-1001'. amount is in the order currency,
    > 0 and <= the order total. Each order can be refunded once. Returns {refund_id, order_id, amount}.
    Errors are JSON: {errorCategory, isRetryable, message}."""
    if PAYMENTS_DOWN:
        return tool_error("transient", "Payment service unavailable. Retry in a few seconds.", retryable=True)
    order = _order(order_id)
    if order is None:
        return tool_error("validation", f"Unknown order_id {order_id!r}. Order ids look like 'ORD-1001'.")
    if not 0 < amount <= order["total"]:
        return tool_error("validation", f"amount must be > 0 and <= the order total ({order['total']:.2f}).")
    if order["status"] == "refunded":
        return tool_error("business", f"{order_id} was already refunded.")
    if order["status"] != "delivered":
        return tool_error("business", f"{order_id} is {order['status']}; only delivered orders can be refunded.")
    refund = {"refund_id": f"RF-{len(store['refunds']) + 1:03d}", "order_id": order_id, "amount": round(amount, 2), "reason": reason}
    store["refunds"].append(refund)
    order["status"] = "refunded"
    return refund


@mcp.resource("policy://refunds")
def refund_policy() -> str:
    """The refund rules the assistant must follow."""
    return REFUND_POLICY


if __name__ == "__main__":
    mcp.run()
