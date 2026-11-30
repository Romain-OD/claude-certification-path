"""Levels 0 and 1: your first calls, then compare models on latency, tokens and cost.

    uv run python hello.py                         # one call with $CLAUDE_MODEL
    uv run python hello.py <model-id> <model-id>   # same prompt on several models

Model IDs: https://platform.claude.com/docs/en/about-claude/models/overview
"""

from __future__ import annotations

import os
import sys
import time

PROMPT = "In two sentences, explain what a token is to a new developer."


def ask(client, model: str, prompt: str = PROMPT, max_tokens: int = 300) -> dict:
    """One call. Returns what you need to compare models."""
    start = time.perf_counter()
    msg = client.messages.create(model=model, max_tokens=max_tokens, messages=[{"role": "user", "content": prompt}])
    return {
        "model": model,
        "seconds": round(time.perf_counter() - start, 2),
        "stop_reason": msg.stop_reason,
        "usage": msg.usage,
        "text": "".join(block.text for block in msg.content if block.type == "text"),
    }


def cost_usd(usage, price: dict, batch: bool = False) -> float:
    """Dollar cost of one call.

    price holds $ per million tokens for YOUR model, copied from the pricing page:
        {"input": ..., "output": ..., "cache_write": ..., "cache_read": ...}
    usage is the `usage` of a response. input_tokens does not include cached tokens:
    cache_creation_input_tokens and cache_read_input_tokens are counted (and priced) separately,
    and both can be None. The Batch API halves the price, and the discounts stack.

    TODO (Level 1)
    """
    tokens = {
        "input": usage.input_tokens,
        "output": usage.output_tokens,
        "cache_write": usage.cache_creation_input_tokens or 0,
        "cache_read": usage.cache_read_input_tokens or 0,
    }
    total = sum(count * price[kind] for kind, count in tokens.items()) / 1_000_000
    return total / 2 if batch else total


def main(argv: list[str]) -> None:
    import anthropic

    models = argv[1:] or [os.environ.get("CLAUDE_MODEL") or sys.exit("Pass model IDs or set CLAUDE_MODEL.")]
    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment
    for model in models:
        r = ask(client, model)
        u = r["usage"]
        print(f"{model}: {r['seconds']}s  stop_reason={r['stop_reason']}  in={u.input_tokens} out={u.output_tokens}")
        print(f"  {r['text']}\n")


if __name__ == "__main__":
    main(sys.argv)
