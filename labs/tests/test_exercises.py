"""Exercise tests: they define "done" for each level and stay red until you do the work.

    uv run pytest -m exercise -k level2      # one level
    uv run pytest -m exercise                # all of them
"""

import asyncio
import json
from collections import Counter
from pathlib import Path

import pytest
import yaml
from anthropic.types import Usage
from mcp import Client

import hello
from evals import run as evals
from extraction import extract as ex
from extraction.schema import Invoice
from fakes import FakeAsyncClient, FakeClient, reply, text, tool_use
from research import coordinator
from support_desk import agent, server

pytestmark = pytest.mark.exercise
REPO = Path(__file__).resolve().parents[2]


# Level 1 ------------------------------------------------------------------------------------------

PRICE = {"input": 3.0, "output": 15.0, "cache_write": 3.75, "cache_read": 0.30}


def test_level1_cost_counts_every_token_type():
    usage = Usage(input_tokens=1_000_000, output_tokens=200_000,
                  cache_creation_input_tokens=400_000, cache_read_input_tokens=2_000_000)
    assert hello.cost_usd(usage, PRICE) == pytest.approx(3.0 + 3.0 + 1.5 + 0.6)
    assert hello.cost_usd(usage, PRICE, batch=True) == pytest.approx((3.0 + 3.0 + 1.5 + 0.6) / 2)


def test_level1_cost_handles_missing_cache_fields():
    assert hello.cost_usd(Usage(input_tokens=2_000, output_tokens=1_000), PRICE) == pytest.approx(0.006 + 0.015)


# Level 2 ------------------------------------------------------------------------------------------

VALID = {
    "vendor": "Northwind Supplies Inc.", "invoice_number": "NW-2026-0042", "invoice_date": "2026-03-14",
    "currency": "USD", "total": 499.5, "po_number": "PO-7781",
    "line_items": [{"description": "Trail maps", "amount": 150.0}, {"description": "Display stand", "amount": 349.5}],
}


def test_level2_request_forces_the_tool_and_wraps_the_document():
    request = ex.build_request("Invoice text", "fake-model")
    assert request["model"] == "fake-model" and request["max_tokens"] > 0
    assert request["tool_choice"] == {"type": "tool", "name": "record_invoice"}
    assert [tool["name"] for tool in request["tools"]] == ["record_invoice"]
    sent = json.dumps(request["messages"])
    assert "<document>" in sent and "Invoice text" in sent


def test_level2_extract_returns_a_validated_invoice():
    client = FakeClient([reply(tool_use("record_invoice", VALID))])
    invoice = ex.extract(client, "doc", "fake-model")
    assert isinstance(invoice, Invoice) and invoice.total == 499.5 and len(client.calls) == 1


def test_level2_retry_sends_the_validation_error_back():
    bad = {**VALID, "invoice_date": "14/03/2026"}
    client = FakeClient([reply(tool_use("record_invoice", bad, id="toolu_bad")), reply(tool_use("record_invoice", VALID))])
    invoice = ex.extract(client, "doc", "fake-model")
    assert str(invoice.invoice_date) == "2026-03-14" and len(client.calls) == 2
    retry = client.calls[1]
    assert retry["tool_choice"] == {"type": "tool", "name": "record_invoice"}
    assert retry["messages"][-2]["role"] == "assistant" and retry["messages"][-1]["role"] == "user"
    result = retry["messages"][-1]["content"][0]
    assert result["type"] == "tool_result" and result["tool_use_id"] == "toolu_bad" and result["is_error"] is True
    assert "invoice_date" in json.dumps(result["content"])


def test_level2_gives_up_after_max_attempts():
    client = FakeClient(lambda kwargs: reply(tool_use("record_invoice", {**VALID, "currency": "dollars"})))
    with pytest.raises(ex.ExtractionError):
        ex.extract(client, "doc", "fake-model", max_attempts=2)
    assert len(client.calls) == 2


def test_level2_batch_has_one_request_per_document():
    docs = ex.load_docs()
    requests = ex.batch_requests(docs, "fake-model")
    assert [r["custom_id"] for r in requests] == [d["id"] for d in docs]
    assert requests[0]["params"] == ex.build_request(docs[0]["text"], "fake-model")


@pytest.mark.parametrize(
    "changes, reason",
    [
        ({}, None),
        ({"invoice_number": None}, "missing_invoice_number"),
        ({"total": 0}, "non_positive_total"),
        ({"currency": "other"}, "currency_other_without_code"),
        ({"total": 520.0}, "line_items_mismatch"),
    ],
)
def test_level2_semantic_checks_route_to_a_human(changes, reason):
    reasons = ex.needs_review(Invoice.model_validate({**VALID, **changes}))
    assert reasons == [] if reason is None else reason in reasons


# Level 3 ------------------------------------------------------------------------------------------

def mcp(action):
    async def go():
        async with Client(server.mcp) as client:
            return await action(client)

    return asyncio.run(go())


def test_level3_get_order_description_guides_the_model():
    tools = mcp(lambda client: client.list_tools()).tools
    description = next(t for t in tools if t.name == "get_order").description
    assert len(description) >= 80 and "ORD-" in description


def test_level3_unknown_order_is_a_structured_validation_error():
    result = mcp(lambda client: client.call_tool("get_order", {"order_id": "ORD-9999"}))
    text = result.content[0].text
    assert text.startswith("{"), f"return tool_error(...) instead of raising; Claude got: {text!r}"
    payload = json.loads(text)
    assert result.is_error and payload["errorCategory"] == "validation" and payload["isRetryable"] is False


def test_level3_escalate_to_human_returns_a_ticket():
    args = {"customer_id": "C-002", "reason": "Refund of 640.00 is above the 200.00 limit",
            "summary": "Tent arrived torn. Customer verified, wants a full refund of ORD-1003."}
    result = mcp(lambda client: client.call_tool("escalate_to_human", args))
    assert not result.is_error and json.loads(result.content[0].text)["ticket_id"]
    assert server.store["escalations"][-1]["customer_id"] == "C-002"


# Level 4 part A -----------------------------------------------------------------------------------

BILAL = {"customer_id": "C-002", "name": "Bilal Haddad", "email": "bilal@example.com", "order_ids": ["ORD-1003", "ORD-1005"]}


async def run_agent(client, message: str, **kwargs) -> str:
    try:
        async with Client(server.mcp) as tools:
            return await agent.run_agent(client, tools, message, "fake-model", **kwargs)
    except BaseExceptionGroup as group:  # the MCP client's task groups wrap errors raised inside them
        error: BaseException = group
        while isinstance(error, BaseExceptionGroup) and len(error.exceptions) == 1:
            error = error.exceptions[0]
        raise error from None


def test_level4_guard_enforces_the_refund_rules():
    guard = agent.Guard()
    refund = {"order_id": "ORD-1005", "amount": 15.0, "reason": "leaks"}
    assert guard.check("issue_refund", refund)["errorCategory"] == "permission"
    assert guard.check("find_customer", {"email": "bilal@example.com"}) is None
    guard.observe("find_customer", {"email": "bilal@example.com"}, BILAL)
    assert guard.check("issue_refund", refund) is None
    assert guard.check("issue_refund", {**refund, "order_id": "ORD-1001"})["errorCategory"] == "permission"
    over = guard.check("issue_refund", {"order_id": "ORD-1003", "amount": 640.0, "reason": "torn"})
    assert over["errorCategory"] == "permission" and "escalate_to_human" in over["message"]


def test_level4_loop_runs_tools_until_end_turn():
    client = FakeAsyncClient([
        reply(tool_use("find_customer", {"email": "ada@example.com"}, id="t1")),
        reply(tool_use("issue_refund", {"order_id": "ORD-1001", "amount": 89.9, "reason": "too small"}, id="t2")),
        reply(text("Refunded 89.90 for ORD-1001.")),
    ])
    answer = asyncio.run(run_agent(client, "I'm ada@example.com, please refund ORD-1001."))
    assert answer == "Refunded 89.90 for ORD-1001." and len(client.calls) == 3
    assert {t["name"] for t in client.calls[0]["tools"]} >= {"find_customer", "issue_refund"}
    assert server.store["refunds"][0]["order_id"] == "ORD-1001"
    history = client.calls[1]["messages"]
    result = history[-1]["content"][0]
    assert history[-2]["role"] == "assistant" and history[-1]["role"] == "user"
    assert result["type"] == "tool_result" and result["tool_use_id"] == "t1" and "C-001" in json.dumps(result["content"])


def test_level4_parallel_tool_calls_answered_in_one_message():
    client = FakeAsyncClient([
        reply(tool_use("find_customer", {"email": "ada@example.com"}, id="a"),
              tool_use("get_order", {"order_id": "ORD-1002"}, id="b")),
        reply(text("Your headlamp has shipped.")),
    ])
    asyncio.run(run_agent(client, "I'm ada@example.com. Where is my headlamp, ORD-1002?"))
    assert [r["tool_use_id"] for r in client.calls[1]["messages"][-1]["content"]] == ["a", "b"]


def test_level4_blocked_and_failed_calls_are_flagged():
    client = FakeAsyncClient([
        reply(tool_use("issue_refund", {"order_id": "ORD-1001", "amount": 10, "reason": "x"}, id="t1"),
              tool_use("find_customer", {"email": "nobody@example.com"}, id="t2")),
        reply(text("I could not verify you.")),
    ])
    asyncio.run(run_agent(client, "Refund ORD-1001, I'm nobody@example.com"))
    blocked, failed = client.calls[1]["messages"][-1]["content"]
    assert blocked["is_error"] is True and "permission" in json.dumps(blocked["content"])
    assert failed["is_error"] is True and "validation" in json.dumps(failed["content"])
    assert server.store["refunds"] == []


def test_level4_max_turns_stops_a_runaway_loop():
    client = FakeAsyncClient(lambda kwargs: reply(tool_use("find_customer", {"email": "ada@example.com"})))
    with pytest.raises(RuntimeError) as stopped:
        asyncio.run(run_agent(client, "loop", max_turns=3))
    assert not isinstance(stopped.value, NotImplementedError), stopped.value
    assert len(client.calls) == 3


# Level 4 part B -----------------------------------------------------------------------------------

READ_ONLY = {"Read", "Grep", "Glob"}


def test_level4b_coordinator_delegates_and_cannot_write():
    tools = set(coordinator.COORDINATOR_TOOLS)
    assert tools & {"Agent", "Task"}
    assert not tools & {"Write", "Edit", "Bash", "NotebookEdit"}


def test_level4b_subagents_get_the_fewest_tools():
    assert set(coordinator.SUBAGENTS) == {"searcher", "synthesizer"}
    for name, spec in coordinator.SUBAGENTS.items():
        assert spec["description"].strip() and spec["prompt"].strip(), name
        assert spec["tools"] and set(spec["tools"]) <= READ_ONLY, name
    assert "source" in coordinator.SUBAGENTS["synthesizer"]["prompt"].lower()


def test_level4b_merge_keeps_every_value_with_its_sources():
    F = coordinator.Finding
    merged = coordinator.merge_findings([
        F("trips_2025", "1.2 million", "c-courier.md", "reached 1.2 million"),
        F("trips_2025", "1.5 million", "b-operator-blog.md", "1.5 million rides"),
        F("trips_2025", "1.2 million", "a-city-report.md", "1.2 million trips"),
        F("stations", "140", "a-city-report.md", "140 docking stations"),
        F("stations", "140", "b-operator-blog.md", "140 stations"),
    ])
    assert merged["trips_2025"] == {
        "values": {"1.2 million": ["a-city-report.md", "c-courier.md"], "1.5 million": ["b-operator-blog.md"]},
        "conflict": True,
    }
    assert merged["stations"]["conflict"] is False


# Level 5 ------------------------------------------------------------------------------------------

def frontmatter(path: Path) -> dict:
    content = path.read_text(encoding="utf-8")
    assert content.startswith("---"), f"{path.name} needs YAML frontmatter"
    return yaml.safe_load(content.split("---", 2)[1]) or {}


def read_json(relative: str) -> dict:
    path = REPO / relative
    assert path.exists(), f"create {relative} at the repository root"
    return json.loads(path.read_text(encoding="utf-8"))


def test_level5_rule_scoped_to_lab_code():
    rules = list((REPO / ".claude" / "rules").glob("*.md"))
    assert rules, "add a rule file in .claude/rules/"
    globs = []
    for rule in rules:
        paths = frontmatter(rule).get("paths") or []
        globs += [paths] if isinstance(paths, str) else paths
    assert any(g.startswith("labs/") and g.endswith(".py") for g in globs)


def test_level5_forked_skill_with_tool_limits():
    skills = list((REPO / ".claude" / "skills").glob("*/SKILL.md"))
    assert skills, "add .claude/skills/<name>/SKILL.md"
    assert any(
        meta.get("name") and meta.get("description") and meta.get("context") == "fork"
        and (meta.get("allowed-tools") or meta.get("disallowed-tools"))
        for meta in map(frontmatter, skills)
    )


def test_level5_settings_hook_and_secret_deny():
    settings = read_json(".claude/settings.json")
    matchers = [hook.get("matcher", "") for hook in settings.get("hooks", {}).get("PostToolUse", [])]
    assert any("Edit" in m or "Write" in m for m in matchers)
    assert any(".env" in rule for rule in settings.get("permissions", {}).get("deny", []))


def test_level5_project_mcp_server():
    servers = read_json(".mcp.json")["mcpServers"]
    assert any("support_desk.server" in " ".join(s.get("args", [])) for s in servers.values())
    assert "${" in json.dumps(servers), "use environment variable expansion"


# Level 6 ------------------------------------------------------------------------------------------

def test_level6_eval_set_covers_risky_segments():
    cases = ex.load_docs()
    segments = Counter(case["segment"] for case in cases)
    assert len(cases) >= 8 and segments["injection"] >= 2 and segments["missing_field"] >= 2
    assert len({case["id"] for case in cases}) == len(cases)


def test_level6_accuracy_per_segment():
    results = [
        {"id": "a", "segment": "standard", "fields": {"vendor": True, "total": True}},
        {"id": "b", "segment": "standard", "fields": {"vendor": True, "total": False}},
        {"id": "c", "segment": "injection", "fields": {"vendor": True, "total": False}},
    ]
    assert evals.by_segment(results) == {"standard": 0.75, "injection": 0.5}


def test_level6_fabricated_values_are_caught():
    results = [
        {"id": "a", "expected": {"po_number": None, "vendor": "X"}, "got": {"po_number": "PO-1", "vendor": "X"}},
        {"id": "b", "expected": {"po_number": None}, "got": None},
        {"id": "c", "expected": {"po_number": None}, "got": {"po_number": None}},
    ]
    assert evals.fabricated(results) == [("a", "po_number")]


def test_level6_harness_scores_a_perfect_model():
    cases = ex.load_docs()

    def perfect(kwargs):
        sent = json.dumps(kwargs["messages"])
        case = next(c for c in cases if json.dumps(c["text"])[1:-1] in sent)
        return reply(tool_use("record_invoice", case["expected"]))

    results = evals.run(FakeClient(perfect), "fake-model", cases)
    assert all(all(r["fields"].values()) for r in results)
    assert set(evals.by_segment(results).values()) == {1.0} and evals.fabricated(results) == []
