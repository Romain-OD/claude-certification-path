# Level 7 — Developer track (CCDV-F)

Goal: turn levels 0–6 into a pass on **Claude Certified Developer – Foundations**.

## The exam at a glance

As of exam guide v1.0. The [exam page](https://anthropic-partners.skilljar.com/claude-certified-developer-foundations-certification)
is the authority: check it before you book.

| | |
|---|---|
| Format | 53 multiple-choice and multiple-response items. Each item says how many answers to pick |
| Time | 120 minutes |
| Passing score | 720, on a scale of 100–1,000 |
| Result | Pass or fail with your scaled score, plus the percentage correct per domain |
| Fee | $125 per attempt. Any partner-tier discount shows at checkout |
| Delivery | Pearson VUE, online proctored or at a test center |
| Recommended experience | 1–5 years of software engineering, and 6+ months of hands-on work with Claude or a similar LLM system. Recommended, not required |
| Validity | 12 months. Renewing on time is a free, non-proctored assessment |

## Courses

- The [Developer path](https://anthropic-partners.skilljar.com/path/claude-developer). Levels 1–5 cover its courses.
- The [CCDV-F prep path](https://anthropic-partners.skilljar.com/path/claude-certified-developer-foundations):
  - [MSO Foundations](https://anthropic-partners.skilljar.com/path/claude-certified-developer-foundations/mso-foundations)
  - [Production-Grade Prompting, Agents & Tool Use](https://anthropic-partners.skilljar.com/path/claude-certified-developer-foundations/production-grade-prompting-agents-tool-use)
  - [Claude Code, MCP & Integration](https://anthropic-partners.skilljar.com/path/claude-certified-developer-foundations/claude-code-mcp-integration)
  - [Production Engineering, Evals & Security](https://anthropic-partners.skilljar.com/path/claude-certified-developer-foundations/production-engineering-evals-security)
  - [Accelerators & IP Contribution](https://anthropic-partners.skilljar.com/path/claude-certified-developer-foundations/accelerators-ip-contribution)
- The exam guide, linked from the exam page. Read its blueprint (section 6) and its sample questions (section 8).

## Blueprint → levels

The weights are each skill's share of the exam, from exam guide v1.0. The descriptions are short summaries; the
guide has the full text.

| Domain | Skill | % | In short | Levels |
|---|---|---|---|---|
| 1 Agents & Workflows (14.7) | Agent architecture | 4.5 | Workflow vs agent, supervisor hierarchies, subagents | [4](04-agents.md) |
| | Agent construction | 5.3 | Agent SDK, custom loops, managed agents (self-hosted or Anthropic-hosted), hooks | [4](04-agents.md) |
| | Patterns & frameworks | 4.9 | Tool loops, subagents, memory, context management; Strands, LangGraph, PydanticAI | [4](04-agents.md), [6](06-production.md) |
| 2 Applications & Integration (33.1) | Understanding requirements | 3.4 | Functional and infrastructure needs from business goals | [6](06-production.md), capstone |
| | Systems life cycle | 2.8 | Build, deploy, operate, maintain | [6](06-production.md), capstone |
| | Claude API mechanics | 6.8 | Messages, tools, streaming, vision, thinking, caching, third-party platforms, batch vs real time | [1](01-how-claude-works.md), [2](02-api-and-structured-output.md), [3](03-tools-and-mcp.md) |
| | Software engineering foundations | 7.4 | REST, JSON, async, git, code review, refactoring | every lab |
| | Application design | 8.6 | Instructions across interfaces, content boundaries, schemas, session hygiene, plugins | [2](02-api-and-structured-output.md), [5](05-claude-code.md) |
| | Configuration management | 4.1 | `CLAUDE.md`, `settings.json`, model and prompt versions, plugin dependencies | [5](05-claude-code.md), [6](06-production.md) |
| 3 Claude Code (3.1) | Claude Code operation | 3.1 | Rules, skills, commands, agents, memory, sessions, headless, auto mode, `/init` | [5](05-claude-code.md) |
| 4 Eval, Testing & Debugging (2.6) | Debugging and error handling | 2.6 | Error types, recovery, trace analysis, integration vs model faults | [3](03-tools-and-mcp.md), [6](06-production.md) |
| 5 Model Selection & Optimization (16.8) | LLM fundamentals | 5.2 | Tokens, context, sampling, fast mode, thinking, effort, zero/one/few-shot | [1](01-how-claude-works.md), [2](02-api-and-structured-output.md) |
| | Technical fundamentals | 6.1 | SDKs that wrap REST APIs, websockets | [0](00-setup.md)–[2](02-api-and-structured-output.md) |
| | Model selection & tradeoffs | 2.7 | Opus vs Sonnet vs Haiku, quality/latency/cost, behavior changes between releases | [1](01-how-claude-works.md), [6](06-production.md) |
| | Cost & token management | 2.8 | Usage tracking, cost models, prompt caching and cache checkpoints | [1](01-how-claude-works.md), [2](02-api-and-structured-output.md) |
| 6 Prompt & Context Engineering (11.0) | Context engineering | 3.8 | Context window, drift and bloat (pruning, compaction), isolation with subagents | [4](04-agents.md), [6](06-production.md) |
| | Prompt engineering | 4.6 | Clarity, few-shot, system vs user, output constraints, iteration, input sanitization | [2](02-api-and-structured-output.md), [6](06-production.md) |
| | Output handling | 2.6 | Structured output, validation, defensive parsing, distrust of confident output | [2](02-api-and-structured-output.md), [6](06-production.md) |
| 7 Security & Safety (8.1) | Application security | 3.2 | Injection, jailbreaks, untrusted input, leaks, personal data, authentication and authorization | [6](06-production.md) |
| | Guardrails & safe deployment | 2.3 | Layered guardrails, least privilege, identity and access | [4](04-agents.md), [6](06-production.md) |
| | Hooks | 1.0 | Hooks that stop destructive actions | [4](04-agents.md), [5](05-claude-code.md) |
| | Identity, secrets & keys | 1.6 | Keys across environments, identity checks, access monitoring | [6](06-production.md) |
| 8 Tools & MCPs (10.6) | Tool implementation | 4.4 | Function calling, descriptions, errors, client vs server tools, approvals, tool sets | [3](03-tools-and-mcp.md), [4](04-agents.md) |
| | MCP server development | 2.1 | Authoring, deploying, resources/tools/prompts, transports | [3](03-tools-and-mcp.md), [5](05-claude-code.md) |
| | Agentic customization | 4.1 | Built-in tool vs custom tool vs skill vs MCP | [3](03-tools-and-mcp.md), [5](05-claude-code.md) |
| | **Total** | **100.0** | | |

## Where to spend your time

- Applications & Integration, Model Selection and Agents & Workflows make up 64.6% of the exam.
- The two biggest skills, application design (8.6) and software engineering foundations (7.4), test engineering
  judgment as much as Claude: REST, JSON, async, git, code review, refactoring. If you rarely ship software, start
  there.
- Claude Code (3.1) and debugging (2.6) are small; levels 5 and 6 are enough.
- Read on your own, because the labs do not cover these:
  - How one instruction behaves in each interface. The raw API adds no system prompt. claude.ai, Claude Desktop
    and Claude Code add their own prompts and tools. The Agent SDK uses a minimal prompt unless you ask for
    [Claude Code's preset](https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts).
  - Websockets, and how SDKs wrap REST APIs.
  - [Plugins](https://code.claude.com/docs/en/plugins/overview) and their dependencies.

## Mock exam

Twelve original questions, weighted like the blueprint. Aim for 10 or more.

**1.** *(D2, API mechanics)* A chat feature waits 20 seconds, then shows the whole answer at once. Users think it
is broken. What is the fix?

A. Switch to the smallest model tier, so that every answer is generated faster.
B. Lower `max_tokens` to 300, so that answers are shorter and arrive sooner.
C. Stream the response with the SDK's streaming helper, and render the text as it arrives.
D. Show a progress spinner, and send the request again if no answer arrives within the first 10 seconds.

<details><summary>Answer</summary>

**C.** The first words appear almost at once: the total time is the same, but the wait feels much shorter. A trades
quality for speed and still shows nothing until the end, B cuts answers short, and D sends duplicate requests while
the first one is still running.

</details>

**2.** *(D2, software engineering)* A web service calls Claude with the synchronous client inside async request
handlers. Under load, requests queue up and time out. What do you change first?

A. Run more server worker processes, so that each blocked handler has less traffic waiting behind it.
B. Wrap every call in a retry with exponential backoff, so that timed-out requests try again.
C. Raise the client timeout to 120 seconds, so that slow requests finish instead of timing out.
D. Use the async client with `await`, and cap concurrency at what your rate limit allows.

<details><summary>Answer</summary>

**D.** A synchronous call blocks the event loop, so every request waits behind the slowest one. A spreads the
problem over more processes without fixing it, B adds load to a queue that is already full, and C makes users wait
longer.

</details>

**3.** *(D2, application design)* To save tokens, an internal assistant keeps one shared message history for all
its users and appends each new question to it. What should change? *Pick two.*

A. Tell the model in the system prompt never to repeat one user's data to another user.
B. Keep a separate conversation for each user and task, stored with that user's session.
C. Put the shared system prompt and reference documents first, and cache them with prompt caching.
D. Summarize the shared history every 50 turns, so that it stays small and cheap to send.

<details><summary>Answer</summary>

**B and C.** One shared history leaks one user's data to the next and grows without limit. B removes the leak, and
C keeps the token savings that sharing was meant to give. A is a request, not a boundary, and D still mixes users.

</details>

**4.** *(D2, configuration management)* A team switches production to a newer model ID. Its output format changes
slightly, and a parser breaks for a day. Which practice would have prevented this?

A. Hard-code the model ID next to each call, and upgrade only when the current model is deprecated.
B. Keep the model ID in configuration, and run the eval suite before each change, with the old ID ready for rollback.
C. Make the parser more tolerant, and retry the request up to three times when the new model's output fails to parse.
D. Ask the model, in the system prompt, to keep exactly the same output format across model versions.

<details><summary>Answer</summary>

**B.** Each model ID is a fixed snapshot, so behavior changes only when you change the ID. Make that change a
reviewed, tested release. A still ships the next model untested, C hides a lasting change behind retries, and D
asks for something a prompt cannot promise.

</details>

**5.** *(D5, LLM fundamentals)* The same prompt gives different answers on two runs, and a colleague files a bug.
What is the best response?

A. Expect variation: constrain the output with a schema or enums, validate it, and evaluate over many runs.
B. Set the temperature to 0, which makes the output identical on every run, and close the bug.
C. Retry each request until two runs agree, and return the answer they agree on.
D. Switch to the largest model tier, which always gives the same answer for the same prompt and the same settings.

<details><summary>Answer</summary>

**A.** The model samples each token, so runs can differ. B lowers the variation but does not remove it, C costs
more and proves nothing, and every model tier samples (D).

</details>

**6.** *(D5, cost and tokens)* In a support chat, turn 30 of a conversation costs far more than turn 3, although
the questions are about as long. Why, and what helps most?

A. Claude writes longer answers as a conversation goes on, so output grows. Lower `max_tokens`.
B. The API adds a surcharge once a conversation passes a number of turns. Start a new one every 10 turns.
C. Tool definitions are billed once for each call made so far. Remove the tools after the first turn.
D. Each request sends the whole history again as input. Cache the stable prefix, and trim or compact old turns.

<details><summary>Answer</summary>

**D.** The Messages API is stateless: every turn sends all earlier messages again, so input tokens grow with the
conversation. Caching makes the repeated prefix cheap, and trimming or compaction keeps the history short. A and C
misread where the tokens go, and B describes a charge that does not exist.

</details>

**7.** *(D1, agent architecture)* A research feature must read 30 long reports to answer one question, and a
single agent runs out of context halfway through. What is the best design?

A. Move to a model with a larger context window, so that a single agent can read all 30 reports in one long pass.
B. Subagents each read a group of reports and return a short summary with sources; a coordinator combines them.
C. Concatenate the reports, and cut each one to its first 2,000 tokens so that all of them fit.
D. Read the reports one at a time in the same conversation, and ask the agent to keep its notes short.

<details><summary>Answer</summary>

**B.** Each subagent reads in its own context, and the coordinator sees only the summaries. A postpones the limit
and spreads attention over 30 reports, C drops evidence, and D still fills one context.

</details>

**8.** *(D1, agent construction)* A team needs an agent that works for hours on asynchronous tasks, and it does not
want to run the agent harness itself. What fits best?

A. A custom agent loop in a serverless function with a 15-minute execution limit, triggered from a queue.
B. Claude Code in an interactive terminal, on a developer's machine that stays on overnight.
C. Claude Managed Agents, with each task started as its own session.
D. The Message Batches API, which processes requests asynchronously within 24 hours.

<details><summary>Answer</summary>

**C.** It is a hosted harness built for long-running, asynchronous work. If the team needed zero data retention,
self-hosted Managed Agents or its own Agent SDK harness would fit better. A times out, B depends on one machine and
one person, and D runs single requests without a tool loop.

</details>

**9.** *(D6, prompt engineering)* An email classifier with five labels keeps confusing "billing" and "refund". What
do you try first?

A. Move every email to a bigger model tier, since these two labels need finer judgment.
B. Ask the model for a confidence score, and send emails scored below 0.8 to a person.
C. Merge "billing" and "refund" into one label, and split them apart afterwards with a few keyword rules in code.
D. State the rule that separates the two labels, and add two or three short examples near the boundary.

<details><summary>Answer</summary>

**D.** Targeted examples at the boundary fix most label mix-ups cheaply; measure the change on your eval set. A
pays more on every email for one confusion, self-rated confidence (B) is poorly calibrated, and C moves the problem
into brittle rules.

</details>

**10.** *(D8, agentic customization)* Every week, the team runs the same 8-step release checklist with Claude Code
in one repository. It needs a shell and two scripts. What should the checklist become?

A. A section in `CLAUDE.md` that lists the eight steps, so that Claude always knows the release process.
B. A project skill with `disable-model-invocation: true` that walks through the steps and runs the two scripts.
C. An MCP server with one tool per step, shared with the other teams in the company.
D. A custom subagent with shell access, which Claude can call whenever it judges a release useful.

<details><summary>Answer</summary>

**B.** It is a repeatable procedure in one repository, started on purpose because it has side effects. A loads in
every session without running anything, C fits a capability shared across apps, and D lets the model start a
release on its own judgment.

</details>

**11.** *(D7, secrets)* An API key shows up in a commit on a public repository. What do you do? *Pick two.*

A. Revoke the key now, and issue a new one through your secret store.
B. Delete the commit, rewrite the history and force-push, so that the key leaves the repository.
C. Make the repository private until its history has been cleaned.
D. Review the key's recent usage, and add secret scanning to the repository.

<details><summary>Answer</summary>

**A and D.** The key was public, so treat it as stolen: revoke it, check what it was used for, and stop the next
leak. B and C do not help on their own, because copies of the key may already exist elsewhere.

</details>

**12.** *(D4, debugging)* A refund agent fails. The trace shows that Claude called `issue_refund` with the right
order and amount. The tool returned "invalid currency", because it sent "€" where the payment API expects "EUR".
What is the fix?

A. Fix the currency mapping in the tool, and add a test that covers each currency you accept.
B. Add "always use ISO 4217 currency codes such as EUR" to the system prompt and to the tool description.
C. Have the agent retry `issue_refund` once, with the currency written out as a word.
D. Switch to a larger model, which follows the payment API's conventions more reliably.

<details><summary>Answer</summary>

**A.** Claude's call was correct, so the fault is in the integration layer. B and D change the model side and leave
the bug in place, and C fails again, because the tool does the conversion.

</details>

## Capstone

The exam guide advises building and running a real Claude application. Build one of your own, end to end, in a new
repository:

1. **A real need.** Write down who uses it, the input, the output, and success criteria with numbers.
2. **The Claude API and at least one tool,** custom or MCP. Force structured output wherever code consumes the
   result.
3. **One rule enforced in code,** a guard or a hook, and untrusted input handled as data.
4. **Tests and evals.** Write offline tests with a fake client. Add an eval set of 15 or more cases in segments,
   including injection and missing data. Report each segment, and count fabrications.
5. **Cost.** Report tokens and dollars per 1,000 runs, before and after one optimization: caching, batching or a
   smaller model.
6. **`DECISIONS.md`.** Write one paragraph each on workflow vs agent, the model choice, tool vs skill vs MCP, and
   what you would change before production.

✅ Done when: a peer clones the repo, runs the offline tests, reads `DECISIONS.md`, then spends 10 minutes challenging
every choice, and each choice holds up.

## Readiness gate

Book the exam when all of these are true:

- The exercise tests of every level pass on your branches.
- You score 10/12 or more on the mock above, and you can explain the answers to the sample questions in the exam
  guide.
- You score 15/18 or more on the [self-assessment](README.md#self-assessment).
- You can explain every "Rules of thumb" list from levels 1–6 without notes.

## Book the exam

- Check [eligibility](https://anthropic-partners.skilljar.com/page/certification-eligibility), then register from
  the [exam page](https://anthropic-partners.skilljar.com/claude-certified-developer-foundations-certification).
- Choose online proctoring or a Pearson VUE test center. For online, read the
  [computer and network setup](https://anthropic-partners.skilljar.com/page/computer-and-network-setup) page before
  exam day. Bring a valid government photo ID with exactly the same name as your registration.
- Need accommodations? Get them approved by Pearson VUE before you schedule.
- To reschedule or cancel, do it at least 24 hours before the exam; after that, the fee is lost. A no-show or a
  late arrival also loses the fee.
- If you fail, the waiting period grows: 14 days after the first attempt, 30 after the second, 90 after the third.
  You get at most 4 attempts in any 12 months, and you pay the fee each time.
- Renew within 12 months with the free assessment. If the credential lapses, you retake the full exam.
- More answers: the [certification FAQ](https://anthropic-partners.skilljar.com/page/faq-certifications).
