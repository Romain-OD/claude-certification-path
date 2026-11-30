"""Level 6: measure extraction quality per segment and catch invented values.

Live run over data/invoices.jsonl (needs ANTHROPIC_API_KEY and CLAUDE_MODEL; one call or more per case):
    uv run python -m evals.run
"""

from __future__ import annotations

import os
import re
import sys
from collections import Counter

from extraction.extract import ExtractionError, extract, load_docs

FIELDS = ("vendor", "invoice_number", "invoice_date", "currency", "currency_other", "total", "po_number")


def _norm(value) -> str:
    return re.sub(r"[^0-9a-z]", "", str(value).casefold())


def score(expected: dict, got: dict | None) -> dict[str, bool]:
    """Field -> correct? None must stay None, totals match within 0.01, text ignores case and punctuation."""
    result = {}
    for field in FIELDS:
        want = expected.get(field)
        have = None if got is None else got.get(field)
        if got is None:
            result[field] = False
        elif want is None or have is None:
            result[field] = want is None and have is None
        elif field == "total":
            result[field] = abs(float(have) - float(want)) <= 0.01
        else:
            result[field] = _norm(have) == _norm(want)
    return result


def run(client, model: str, cases: list[dict]) -> list[dict]:
    """One result per case: {id, segment, expected, got, fields}. got is None when extraction failed."""
    results = []
    for case in cases:
        try:
            got = extract(client, case["text"], model).model_dump(mode="json")
        except ExtractionError:
            got = None
        results.append({"id": case["id"], "segment": case["segment"], "expected": case["expected"],
                        "got": got, "fields": score(case["expected"], got)})
    return results


def by_segment(results: list[dict]) -> dict[str, float]:
    """Share of correct fields per segment, e.g. {"standard": 1.0, "injection": 0.71}.

    TODO (Level 6). An average over all cases hides the segment that fails.
    """
    correct: Counter = Counter()
    checked: Counter = Counter()
    for result in results:
        correct[result["segment"]] += sum(result["fields"].values())
        checked[result["segment"]] += len(result["fields"])
    return {segment: correct[segment] / checked[segment] for segment in checked}


def fabricated(results: list[dict]) -> list[tuple[str, str]]:
    """(case id, field) pairs where the document had no value (expected None) but the model returned one.

    TODO (Level 6). Failed extractions (got is None) invented nothing: skip them.
    """
    return [
        (result["id"], field)
        for result in results if result["got"] is not None
        for field, want in result["expected"].items()
        if want is None and result["got"].get(field) is not None
    ]


if __name__ == "__main__":
    import anthropic

    model = os.environ.get("CLAUDE_MODEL") or sys.exit("Set CLAUDE_MODEL to a model ID (see the models overview page).")
    cases = load_docs()
    print("cases per segment:", dict(Counter(c["segment"] for c in cases)))
    results = run(anthropic.Anthropic(), model, cases)
    for segment, accuracy in sorted(by_segment(results).items()):
        print(f"{segment:<16}{accuracy:7.0%}")
    print("fabricated:", fabricated(results) or "none")
