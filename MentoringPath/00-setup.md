# Level 0 — Setup

Goal: get access to the courses, know exactly what your exam measures, and have green labs.

## Courses and exams

| | Developer | Architect |
|---|---|---|
| Learning path | [Claude Developer](https://anthropic-partners.skilljar.com/path/claude-developer) | [Claude Architect](https://anthropic-partners.skilljar.com/path/claude-architect) |
| Exam prep | [CCDV-F prep path](https://anthropic-partners.skilljar.com/path/claude-certified-developer-foundations) | [CCAR-F prep courses](https://anthropic-partners.skilljar.com/page/claude-certified-architect-foundations-prep-courses) |
| Exam page and guide | [CCDV-F](https://anthropic-partners.skilljar.com/claude-certified-developer-foundations-certification) | [CCAR-F](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) |

The partner academy needs a Claude Partner Network account: check the
[eligibility page](https://anthropic-partners.skilljar.com/page/certification-eligibility). No access yet? Start with
the free twins on [Anthropic Academy](https://anthropic.skilljar.com/) listed in [Resources](../Resources/README.md).

## Read the exam guide first

Download the guide from your exam page and read all of it. It is the authoritative scope, and it tells you:
- the domains and their weights, which the track pages turn into a study plan;
- the item format: multiple-choice and multiple-response, and each item says how many answers to select;
- the rules: proctored, closed book, under NDA.

Testing online? Check the [computer and network setup](https://anthropic-partners.skilljar.com/page/computer-and-network-setup)
early, and skim the [certification FAQ](https://anthropic-partners.skilljar.com/page/faq-certifications).

## Tools

- [uv](https://docs.astral.sh/uv/getting-started/installation/): runs the labs and installs Python if needed.
- [Claude Code](https://code.claude.com/docs/en/quickstart): from Level 5.
- An [API key](https://platform.claude.com/docs/en/get-api-key) for optional live runs. Set a low spend limit.

## Exercise

1. Clone this repo. In `labs/`, run `uv run pytest`: everything passes, no key needed.
2. Run `uv run pytest -m exercise`: everything fails with `NotImplementedError` or an assertion. That is your to-do list.
3. Optional, with a key: set `ANTHROPIC_API_KEY` and `CLAUDE_MODEL` (pick an ID on the
   [models overview](https://platform.claude.com/docs/en/about-claude/models/overview)), then `uv run python hello.py`.
   Find `stop_reason` and the token counts in the output.
4. Score the [self-assessment](README.md#self-assessment) and write down a target exam date.

✅ Done when: the offline tests are green and you can name your exam's three heaviest domains without looking.

## Check yourself

**1.** You sit CCAR-F and want 10 minutes left at the end to review flagged items. How long can you spend per
scenario?

<details><summary>Answer</summary>

About 27 minutes. 4 scenarios share 110 minutes; 60 items in 120 minutes is 2 minutes per item.

</details>

**2.** You fail by a small margin. What does the score report give you to plan the retake?

<details><summary>Answer</summary>

Your scaled score and the percentage of correct items per domain. Retake the levels that map to your weakest
domains: the track pages map each domain to levels.

</details>

**3.** Why do the lab tests pass without an API key, and why is that a feature?

<details><summary>Answer</summary>

They script Claude's replies with `fakes.py`. Tests are deterministic, free and fast, so they can run on every change
and in CI. Model quality is measured separately, with evals (Level 6).

</details>
