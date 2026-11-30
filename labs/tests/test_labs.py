"""Offline checks of the provided code. They pass on a fresh clone: `uv run pytest`."""

import asyncio
import json

import pytest
from mcp import Client

import hello
from evals.run import score
from extraction.extract import load_docs
from extraction.schema import INVOICE_TOOL, Invoice
from fakes import FakeClient, reply, text, tool_use
from support_desk import server
from support_desk.agent import to_claude_tools


def call(name: str, args: dict) -> tuple[bool, str]:
    async def go():
        async with Client(server.mcp) as client:
            result = await client.call_tool(name, args)
            return bool(result.is_error), result.content[0].text

    return asyncio.run(go())


def test_fakes_build_real_messages_and_record_calls_at_call_time():
    assert reply(text("hi")).stop_reason == "end_turn"
    assert reply(tool_use("find_customer", {"email": "a@example.com"})).stop_reason == "tool_use"
    client = FakeClient([reply(text("hi"))])
    history = [{"role": "user", "content": "x"}]
    client.messages.create(model="m", max_tokens=10, messages=history)
    history.append({"role": "assistant", "content": "later change"})
    assert client.calls[0]["messages"] == [{"role": "user", "content": "x"}]


def test_hello_reports_what_you_compare_models_on():
    result = hello.ask(FakeClient([reply(text("A token is..."))]), "fake-model")
    assert (result["stop_reason"], result["usage"].output_tokens, result["text"]) == ("end_turn", 20, "A token is...")


def test_server_exposes_tools_and_refund_policy():
    async def go():
        async with Client(server.mcp) as client:
            names = {t.name for t in (await client.list_tools()).tools}
            policy = (await client.read_resource("policy://refunds")).contents[0].text
            return names, policy

    names, policy = asyncio.run(go())
    assert {"find_customer", "get_order", "issue_refund"} <= names
    assert "200.00" in policy


def test_find_customer_returns_ids_the_agent_needs():
    is_error, body = call("find_customer", {"email": "ADA@example.com "})
    assert not is_error
    assert json.loads(body)["order_ids"] == ["ORD-1001", "ORD-1002"]


@pytest.mark.parametrize(
    "tool, args, category",
    [
        ("find_customer", {"email": "nobody@example.com"}, "validation"),
        ("issue_refund", {"order_id": "ORD-9999", "amount": 10, "reason": "x"}, "validation"),
        ("issue_refund", {"order_id": "ORD-1003", "amount": 700, "reason": "x"}, "validation"),
        ("issue_refund", {"order_id": "ORD-1002", "amount": 10, "reason": "x"}, "business"),
        ("issue_refund", {"order_id": "ORD-1004", "amount": 10, "reason": "x"}, "business"),
    ],
)
def test_errors_are_structured_and_not_retryable(tool, args, category):
    is_error, body = call(tool, args)
    payload = json.loads(body)
    assert is_error and payload["errorCategory"] == category and payload["isRetryable"] is False


def test_outage_is_transient_and_retryable(monkeypatch):
    monkeypatch.setattr(server, "PAYMENTS_DOWN", True)
    is_error, body = call("issue_refund", {"order_id": "ORD-1005", "amount": 15, "reason": "leaks"})
    payload = json.loads(body)
    assert is_error and payload["errorCategory"] == "transient" and payload["isRetryable"] is True


def test_an_order_is_refunded_once():
    first = call("issue_refund", {"order_id": "ORD-1005", "amount": 15, "reason": "leaks"})
    again = call("issue_refund", {"order_id": "ORD-1005", "amount": 15, "reason": "leaks"})
    assert not first[0] and json.loads(first[1])["refund_id"] == "RF-001"
    assert again[0] and json.loads(again[1])["errorCategory"] == "business"


def test_mcp_tools_convert_to_claude_tools():
    async def go():
        async with Client(server.mcp) as client:
            return to_claude_tools((await client.list_tools()).tools)

    refund = next(t for t in asyncio.run(go()) if t["name"] == "issue_refund")
    assert set(refund) == {"name", "description", "input_schema"}
    assert refund["input_schema"]["required"] == ["order_id", "amount", "reason"]


def test_invoice_schema_makes_absent_fields_required_but_nullable():
    schema = INVOICE_TOOL["input_schema"]
    assert {"invoice_number", "invoice_date", "po_number"} <= set(schema["required"])
    assert {"type": "null"} in schema["properties"]["po_number"]["anyOf"]


def test_every_eval_case_expects_a_valid_invoice():
    for case in load_docs():
        Invoice.model_validate(case["expected"])


def test_score_is_strict_about_nulls_and_lenient_about_formatting():
    expected = {"vendor": "Acme Ltd.", "total": 10.0, "po_number": None}
    got = {"vendor": "ACME LTD", "total": 10.004, "po_number": "PO-1"}
    result = score(expected, got)
    assert result["vendor"] and result["total"] and not result["po_number"]
    assert not any(score(expected, None).values())
