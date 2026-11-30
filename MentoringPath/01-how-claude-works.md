# Level 1 — How Claude works

Goal: reason about tokens, context, model tiers and cost with numbers, the way the exams expect.

## Courses

- [AI Capabilities and Limitations](https://anthropic-partners.skilljar.com/path/claude-developer/ai-capabilities-and-limitations)
  ([public](https://academy.claude.com/courses/ai-capabilities-and-limitations))
- [AI Fluency for Builders](https://anthropic-partners.skilljar.com/path/claude-developer/ai-fluency-for-builders)
- [Claude Platform & Model Foundations](https://anthropic-partners.skilljar.com/path/claude-developer/claude-platform-model-foundations)
- [Choosing the right Claude model](https://academy.claude.com/tutorials/choosing-the-right-claude-model) and
  [How context affects Claude's performance and cost](https://anthropic-partners.skilljar.com/how-context-affects-claudes-performance-and-cost)
- Docs: [models overview](https://platform.claude.com/docs/en/about-claude/models/overview),
  [choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model),
  [pricing](https://platform.claude.com/docs/en/about-claude/pricing),
  [context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows),
  [adaptive thinking](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost),
  [effort](https://platform.claude.com/docs/en/build-with-claude/effort),
  [fast mode](https://platform.claude.com/docs/en/build-with-claude/fast-mode)

## Key ideas

- **Tokens are the unit of everything**: context size, latency and price. Output tokens cost several times more
  than input tokens, and they are generated one at a time, so output length drives latency.
- **The API is stateless.** Each call sends the whole conversation: system prompt, tool definitions, history,
  documents. Long conversations get slower and more expensive on every turn.
- **The context window is a budget, not a goal.** Irrelevant text costs money and dilutes attention. Retrieve what
  the task needs instead of pasting everything.
- **Sampling is non-deterministic.** The same prompt can give different answers, so test on sets of cases, not one.
- **Models are plausible-text generators.** They can be confidently wrong and know nothing after their training
  cutoff. Ground them with sources, ask for citations, and allow "not stated".
- **Tiers trade capability for speed and cost**: Opus for the hardest reasoning, Sonnet for most production work,
  Haiku for fast, high-volume, simpler tasks. Check the models overview for the current lineup.
- **Thinking is a dial.** Adaptive thinking and the effort parameter spend more tokens and latency for quality on
  hard tasks, and less on easy ones. Manual thinking budgets (`budget_tokens`) are deprecated on recent models.
  Fast mode speeds up output on supported models.
- **Cost levers stack.** [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  bills repeated prefixes at a fraction of the input price after one cache write (1.25× for 5 minutes, 2× for
  1 hour). The [Batch API](https://platform.claude.com/docs/en/build-with-claude/batch-processing) halves the price
  of work that can wait up to 24 hours.
- **Model IDs and behavior change** across releases. Pin a version in configuration, re-run your evals before
  you upgrade, and watch the [deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations).

## Rules of thumb the exams reward

- Pick the cheapest model that passes your eval, not the biggest one "to be safe" nor the smallest at any cost.
- Non-urgent bulk work → Batch API. Same long prefix on many calls → prompt caching. A user is waiting → stream.
- `max_tokens` is a cap, not a length instruction: it truncates (`stop_reason: "max_tokens"`). Ask for brevity in
  the prompt.
- More context is not free: relevant beats complete.
- Never hard-code model IDs in code: read them from configuration.

## Exercise

Branch `ex/1-cost`.

1. Implement `cost_usd` in [`labs/hello.py`](../labs/hello.py). The pricing page tells you how each token type is billed.
2. `uv run pytest -m exercise -k level1`.
3. Optional, live: `uv run python hello.py <small-model-id> <large-model-id>`. Compare seconds and tokens, then add
   each model's price and print the cost of 1,000 such calls.
4. Optional: write 5 prompts from your job with expected answers. Run them on two tiers and note which tier you would
   ship, and why, in one sentence with numbers.

✅ Done when: `-k level1` is green and you can price 1,000 calls of a real use case on two tiers.

## Check yourself

**1.** A support app sends the same 30,000-token product manual with every question, about 2,000 calls an hour,
and users wait for the answer. Which change cuts input cost the most without hurting latency?

A. Send the requests through the Batch API.
B. Put the manual at the start of the prompt and cache it.
C. Lower `max_tokens`.
D. Ask the model to summarize the manual at the start of each request.

<details><summary>Answer</summary>

**B.** A long prefix reused within minutes is the textbook case for prompt caching: cache reads cost a fraction of
the input price. Batch (A) breaks the real-time need, `max_tokens` (C) only caps output, and D adds a call and tokens.

</details>

**2.** A response ends mid-sentence with `stop_reason: "max_tokens"`. What happened, and what do you change?

<details><summary>Answer</summary>

The output hit the cap you set: it is truncation, not a model error. Raise `max_tokens`, or ask for a shorter answer.
If you parse the output, treat a truncated response as invalid.

</details>

**3.** On your 200 labeled cases, the small tier scores 96% and the mid tier 98% at about three times the price.
Errors go to a human review queue anyway. Which do you ship?

<details><summary>Answer</summary>

It depends on the success criterion you agreed beforehand. If 96% meets it, ship the small tier and route
low-confidence or failed-validation cases to review, or to the bigger model. Decide on measured quality, latency and
cost, never on the tier name.

</details>

**4.** `usage` shows `input_tokens: 1200`, `cache_read_input_tokens: 50000`, `cache_creation_input_tokens: 0`.
Which is true?

A. All 51,200 tokens were billed at the full input price, cached or not.
B. The cache read was free: you paid only for the 1,200 input tokens.
C. Caching failed: a cache hit needs `cache_creation_input_tokens` above 0.
D. 50,000 tokens were billed at the cache-read rate and 1,200 at the input rate.

<details><summary>Answer</summary>

**D.** Cached tokens are counted separately from `input_tokens` and billed at the cache-read rate: a fraction of
the input price, but not free (B). Nothing was written because the cache was already warm from an earlier call,
which is a hit, not a failure (C).

</details>

**5.** A user asks about last week's price change and Claude answers confidently. No tools are enabled. What is the
risk, and the fix?

<details><summary>Answer</summary>

The model has a training cutoff and no live data, so the answer may be invented. Give it the source (retrieval or a
search tool), ask it to cite, and allow it to say it does not know.

</details>
