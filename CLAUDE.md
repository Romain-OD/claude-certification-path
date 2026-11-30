# CLAUDE.md

Markdown mentoring path for the Claude certifications, plus Python labs in `labs/`.

## Verify your work
- Code changes: from `labs/`, `uv run pytest` must pass. Never report done on a red run.
- Exercise tests (`uv run pytest -m exercise`) are red on `main` on purpose. Reference answers live on the `solutions` branch.
- Doc changes: relative links must resolve, and external links point to official docs or courses.

## Rules
- Keep pages short and opinionated. Link to the courses and docs instead of copying them.
- Never paste exam-guide prose, course content or official sample questions. Practice questions must be original.
- No live exam items, ever: the exams are under NDA.
- Every MentoringPath level ends with `## Exercise`, a `✅ Done when:` line and `## Check yourself`.
- Lab code reads the model ID from `CLAUDE_MODEL`. Never hard-code model IDs: they change.
- Tests stay offline and free: script Claude with `labs/fakes.py`. Real API calls are opt-in and marked `live`.
- On Windows, never pipe non-ASCII text through PowerShell: it becomes `?`. Write files with an editor or Python.
