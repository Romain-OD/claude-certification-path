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
# Subagents draw their tools from this pool, so it also holds what the searchers need.
COORDINATOR_TOOLS: list[str] = ["Agent", "Read", "Grep", "Glob"]

# TODO (Level 4B): two subagents, "searcher" and "synthesizer". Each value holds AgentDefinition fields:
# description (when to use it), prompt (its system prompt), tools (the fewest that do the job), model (optional).
# An empty tools list does not mean "no tools": a subagent with zero tools fails to launch.
SUBAGENTS: dict[str, dict] = {
    "searcher": {
        "description": "Finds facts in the research notes. Use for every factual sub-question; "
                       "run one per independent sub-question, in parallel.",
        "prompt": """You search the markdown notes in the current directory for facts that answer your task.
Return findings as JSON objects: {claim, value, source, excerpt, published}.
- claim: a short snake_case key, the same key for the same fact in every file (e.g. trips_2025)
- excerpt: copied word for word; source: the file name; published: from the front matter
- Report what each note says, including what it counts. Do not reconcile sources or pick one.
- If no note answers, say so. Never infer or compute a number.""",
        "tools": ["Read", "Grep", "Glob"],
        "model": "haiku",
    },
    "synthesizer": {
        "description": "Turns findings into a report. Use once, after searching, with every finding in the prompt.",
        "prompt": """You write a short research report from the findings given in your task.
- Keep the source of every value.
- When sources disagree, keep every value, say which source gives which, and explain any
  difference in scope the notes show. Never pick a winner silently.
- A source that repeats another source is not independent confirmation.
- List coverage gaps. You may Read a note to check an excerpt; do not search for new facts.""",
        "tools": ["Read"],
        "model": "sonnet",
    },
}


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
    merged: dict[str, dict] = {}
    for finding in findings:
        entry = merged.setdefault(finding.claim, {"values": {}, "conflict": False})
        sources = entry["values"].setdefault(finding.value, [])
        if finding.source not in sources:
            sources.append(finding.source)
    for entry in merged.values():
        for sources in entry["values"].values():
            sources.sort()
        entry["conflict"] = len(entry["values"]) > 1
    return merged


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
