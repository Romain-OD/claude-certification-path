---
name: review-lab
description: Review the lab work for one level of the mentoring path. Use when asked to review, check or give feedback on a level, e.g. "review my level 4".
argument-hint: "[level 1-6]"
context: fork
allowed-tools: Read Grep Glob Bash(uv run --directory labs pytest *)
disallowed-tools: Edit Write NotebookEdit
---

Review the lab work for level $ARGUMENTS. Do not change any file.

1. Run `uv run --directory labs pytest -m exercise -k level$ARGUMENTS -q` and note each failure.
2. Read the level page `MentoringPath/0$ARGUMENTS-*.md`, mainly its Exercise and "Rules of thumb" sections.
3. Read the code that holds the level's TODOs.

Reply with:

- **Tests**: passed and failed counts, and the cause of each failure in one line.
- **Rules of thumb**: every rule the code breaks, with file and line.
- **Next step**: the single most useful change.
