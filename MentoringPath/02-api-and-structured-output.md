# Level 2 — API & structured output

Goal: call the Messages API like a professional and get valid, honest JSON out of messy documents, every time.

## Courses

- [Claude Platform 101](https://anthropic-partners.skilljar.com/path/claude-developer/claude-platform-101)
- [Building with the Claude API](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api)
  ([public](https://anthropic.skilljar.com/claude-with-the-anthropic-api))
- Docs: [Messages API](https://platform.claude.com/docs/en/api/messages),
  [stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons),
  [prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices),
  [structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs),
  [tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview),
  [batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing),
  [streaming](https://platform.claude.com/docs/en/build-with-claude/streaming),
  [vision](https://platform.claude.com/docs/en/build-with-claude/vision),
  [PDF support](https://platform.claude.com/docs/en/build-with-claude/pdf-support),
  [errors](https://platform.claude.com/docs/en/api/errors),
  [rate limits](https://platform.claude.com/docs/en/api/rate-limits)

## Key ideas

- **A request** is `model`, `max_tokens`, `system`, alternating `messages`, and optionally `tools`, `tool_choice`,
  `thinking`, `stream`. **A response** is a list of `content` blocks (`text`, `tool_use`, `thinking`), a
  `stop_reason` and `usage`. Images and PDFs go in as content blocks too.
- **Prompting**: role and rules in the system prompt; documents inside XML tags, marked as data; explicit
  criteria instead of adjectives; what to do when information is missing; 3–5 diverse examples for formats and
  edge cases.
- **Three ways to get JSON**, from weakest to strongest:
  1. "Reply in JSON" in the prompt: works until it doesn't.
  2. Forced tool use, `tool_choice: {"type": "tool", "name": ...}`: Claude must call that tool, and its input follows
     the schema. Validate anyway. `{"type": "any"}` forces *a* tool when several schemas fit different documents.
     Some newer models reject both with a 400 (see
     [forcing tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#forcing-tool-use)):
     on those, use `auto` with a strict tool, or structured outputs. The Architect exam still tests `tool_choice`.
  3. [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs): JSON outputs
     (`output_config.format`) or strict tools (`strict: true`) constrain decoding to the schema.
- **Schema design prevents fabrication.** A required, non-null field forces the model to put *something* there.
  Make absent-able fields nullable and say "null if absent". Use an enum with `"other"` plus a detail field.
- **Valid is not correct.** A schema checks shape, not values: totals that do not add up still validate. Add
  semantic checks and send doubtful records to a human.
- **Retry with the error.** Send the validation error back as a `tool_result` with `is_error: true` and ask again.
  Retries fix format mistakes; they cannot recover a value the document does not contain. Cap attempts.
- **Batches** are half price and finish within 24 hours, with results matched by `custom_id` in any order. Each
  request is a single call: no multi-turn tool loop inside a batch.

```python
batch = client.messages.batches.create(requests=batch_requests(docs, model))
while client.messages.batches.retrieve(batch.id).processing_status != "ended":
    time.sleep(60)
for item in client.messages.batches.results(batch.id):
    if item.result.type == "succeeded":
        handle(item.custom_id, item.result.message)
    else:  # errored, canceled or expired: resubmit only these
        failed.append(item.custom_id)
```

- **Errors**: fix 400s, never retry them. Retry 429, 529 and 5xx with exponential backoff (the SDKs do it for you,
  and honor `retry-after`). Streaming does not lower cost; it shows the first tokens sooner.

## Rules of thumb the exams reward

- Need a guaranteed shape → structured outputs or forced tool use, never "please reply in JSON".
- A field can be absent → nullable, plus "null if absent" in its description.
- Retry with the specific validation error. Don't retry for information the source does not have.
- Schema-valid is not correct: add semantic checks and human review for doubtful records.
- Batch anything that can wait; never what a user or a blocking pipeline step waits for.
- Varied or ambiguous inputs → a few diverse examples beat more instructions.
- "Flag it when X or Y" beats "be conservative".

## Exercise

Branch `ex/2-extract`.

1. In [`labs/extraction/extract.py`](../labs/extraction/extract.py), implement `build_request`, `extract`,
   `batch_requests` and `needs_review`. Read the field descriptions in [`schema.py`](../labs/extraction/schema.py).
2. `uv run pytest -m exercise -k level2`.
3. Optional, live, on a model that accepts forced tool use: `uv run python -m extraction.extract inv-003` (fields
   missing) and `inv-004` (a note in the document gives orders). Check the nulls, and that the note was ignored.
4. Optional: in a scratch copy, make `po_number` a required `str` and run `inv-003` again. What does Claude put there?
5. Optional, stretch: in a scratch copy, make the live run work on a model that rejects forced tool use: `auto`,
   `"strict": true` on the tool, and a retry when Claude answers in text instead of calling it.

✅ Done when: `-k level2` is green and you can explain what the retry can fix, and what it cannot.

## Check yourself

**1.** Your prompt says "Return JSON only". About 2% of responses add a sentence after the JSON and break the parser.
What is the best fix?

A. Repeat "JSON ONLY" in capitals at the end of the prompt.
B. Lower the temperature, so that the output follows the instruction more consistently.
C. Strip everything after the last `}` with a regex before parsing.
D. Use structured outputs or a forced tool call with the schema, and validate the result.

<details><summary>Answer</summary>

**D.** It moves the format from a request to a guarantee. A and B make failures rarer, not impossible; C hides the
symptom and breaks on nested or truncated output.

</details>

**2.** When an invoice has no PO number, the model fills `po_number` with the invoice number. Which change helps most?

A. Make `po_number` a required string so the model pays more attention.
B. Remove the field and parse PO numbers with a regex.
C. Make `po_number` nullable and describe it as "null if absent".
D. Keep the field required, and add "never guess" to its description.

<details><summary>Answer</summary>

**C.** A required, non-null field leaves no honest answer, so the model invents one, whatever the description says.
A nullable field with clear guidance makes "absent" a valid output.

</details>

**3.** Validation fails because `invoice_date` came back as `14/03/2026`. What do you send on the retry?

<details><summary>Answer</summary>

The same conversation, plus Claude's previous turn and a `tool_result` for that `tool_use_id` with `is_error: true`
and the validation error (field and expected format), with the tool still forced. Re-sending the identical request
invites the identical mistake. If the date were missing from the document, no retry would help: that's a case for
`null` and review.

</details>

**4.** One supplier's layout prints "Bill to" before "From", and the model reports the buyer as the vendor on those
invoices only. What is the most effective fix?

<details><summary>Answer</summary>

Add a few-shot example with that layout, showing the correct vendor and one line on why. Examples fix
layout-specific confusion better than more general instructions. Then add the case to your eval set (Level 6).

</details>

**5.** To save 50%, a team wants to run its pre-merge review check, which developers wait for, through the Batch API.
Good idea?

<details><summary>Answer</summary>

No. A batch can take up to 24 hours, which would block merges. Keep the blocking check synchronous (cache the shared
prompt, try a smaller model), and move the non-blocking work, such as a nightly full-repo audit, to batches.

</details>
