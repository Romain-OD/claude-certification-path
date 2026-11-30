"""Level 4 part B: a multi-agent research pipeline with the Claude Agent SDK.

The coordinator does not research by itself: it delegates through the Agent tool
(named Task before Claude Code 2.1.63, and in exam guide v1.0) to two subagents.

Live run (needs `uv sync --group agents`, ANTHROPIC_API_KEY; costs cents):
    uv run python -m research.coordinator
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from pathlib import Path

NOTES_DIR = Path(__file__).resolve().parents[1] / "data" / "research"
QUESTION = "How many bike-share trips were taken in Lumen Bay in 2025, and how many stations are there?"

COORDINATOR_PROMPT = """You coordinate research over the notes in the current directory.
1. Delegate searching to the searcher subagent. Independent sub-questions can go to parallel searchers.
2. Subagents see nothing of this conversation: put the question, the file names and the findings
   they need directly in each prompt.
3. Pass all findings to the synthesizer and return its findings, summary and coverage gaps.
Never drop a finding because another source disagrees with it."""

REPORT_SCHEMA = {
    "type": "object",
    "properties": {
        "findings": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "claim": {"type": "string"},
                    "value": {"type": "string"},
                    "source": {"type": "string"},
                    "excerpt": {"type": "string"},
                    "published": {"type": "string"},
                },
                "required": ["claim", "value", "source", "excerpt"],
            },
        },
        "summary": {"type": "string"},
        "gaps": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["findings", "summary", "gaps"],
}

# TODO (Level 4B): the coordinator's tools. It must be able to delegate, and must not write or run commands.
COORDINATOR_TOOLS: list[str] = []

# TODO (Level 4B): two subagents, "searcher" and "synthesizer". Each value holds AgentDefinition fields:
# description (when to use it), prompt (its system prompt), tools (the fewest that do the job), model (optional).
# An empty tools list does not mean "no tools": a subagent with zero tools fails to launch.
SUBAGENTS: dict[str, dict] = {}


@dataclass(frozen=True)
class Finding:
    claim: str  # short key shared by findings about the same fact, e.g. "trips_2025"
    value: str
    source: str  # file name
    excerpt: str  # verbatim quote that supports the value
    published: str | None = None


def merge_findings(findings: list[Finding]) -> dict[str, dict]:
    """Group findings by claim without picking a winner.

    Returns {claim: {"values": {value: [sources, sorted]}, "conflict": True if 2+ distinct values}}.
    TODO (Level 4B). Deterministic code does this better than a prompt: it never drops a value.
    """
    raise NotImplementedError("Level 4B: merge_findings")


async def main(question: str = QUESTION) -> None:
    from claude_agent_sdk import AgentDefinition, ClaudeAgentOptions, ResultMessage, query

    options = ClaudeAgentOptions(
        system_prompt=COORDINATOR_PROMPT,
        tools=COORDINATOR_TOOLS,  # what exists in the session
        allowed_tools=COORDINATOR_TOOLS,  # what runs without asking (does not restrict by itself)
        agents={name: AgentDefinition(**spec) for name, spec in SUBAGENTS.items()},
        cwd=NOTES_DIR,
        setting_sources=[],  # isolated: ignore CLAUDE.md and settings files
        max_turns=20,
        output_format={"type": "json_schema", "schema": REPORT_SCHEMA},
    )
    async for message in query(prompt=question, options=options):
        if isinstance(message, ResultMessage):
            report = message.structured_output or {}
            print(report.get("summary", message.result))
            merged = merge_findings([Finding(**f) for f in report.get("findings", [])])
            for claim, entry in merged.items():
                flag = "CONFLICT" if entry["conflict"] else "agreed"
                print(f"- {claim} [{flag}]: {entry['values']}")
            print("gaps:", report.get("gaps") or "none")
            print(f"turns: {message.num_turns}, cost: ${message.total_cost_usd or 0:.4f}")


if __name__ == "__main__":
    asyncio.run(main())
