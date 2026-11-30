# Level 8 — Architect track (CCAR-F)

Goal: turn levels 0–6 into a pass on **Claude Certified Architect – Foundations**, and learn to reason from a
scenario.

## The exam at a glance

As of exam guide v1.0. The [exam page](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification)
is the authority: check it before you book.

| | |
|---|---|
| Format | 60 multiple-choice and multiple-response items. Each item says how many answers to pick |
| Structure | 4 scenarios, drawn at random from 6. Each scenario frames a set of questions |
| Time | 120 minutes |
| Passing score | 720, on a scale of 100–1,000 |
| Result | Pass or fail with your scaled score, plus the percentage correct per domain |
| Fee | $125 per attempt. Any partner-tier discount shows at checkout |
| Delivery | Pearson VUE, online proctored or at a test center |
| Recommended experience | 6+ months building with the Claude API, the Agent SDK, Claude Code and MCP |
| Validity | 12 months. Renewing on time is a free, non-proctored assessment |

## Courses

- The [Architect path](https://anthropic-partners.skilljar.com/path/claude-architect). Levels 1–5 cover its shared
  courses. Its three role courses are about delivery, which the labs do not cover:
  - [Product Foundations](https://anthropic-partners.skilljar.com/path/claude-architect/product-foundations): the
    Claude products, and how to match a deployment path to a client's infrastructure.
  - [Deployment Architecture](https://anthropic-partners.skilljar.com/path/claude-architect/deployment-architecture):
    deployment paths, feature gaps between them, proxies and gateways, data residency.
  - [Delivery Methodology](https://anthropic-partners.skilljar.com/path/claude-architect/delivery-methodology):
    qualifying a use case, designing a pilot, capturing a baseline, adoption and risk.
- The [CCAR-F prep courses](https://anthropic-partners.skilljar.com/page/claude-certified-architect-foundations-prep-courses)
  page. Levels 1–5 cover most of its courses; it also lists courses on Claude through Amazon Bedrock and Google
  Cloud.
- The exam guide, linked from the exam page. Read its scenarios (section 5), task statements (section 6),
  preparation exercises (section 8) and sample questions (section 9).
- Docs: [enterprise deployment overview](https://code.claude.com/docs/en/third-party-integrations),
  [Amazon Bedrock](https://platform.claude.com/docs/en/build-with-claude/claude-on-amazon-bedrock),
  [Google Cloud](https://platform.claude.com/docs/en/build-with-claude/claude-on-vertex-ai),
  [Microsoft Foundry](https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry).

## Task statements → levels

Domain weights from exam guide v1.0. The descriptions are short summaries; the guide has the full text.

| Domain | Task | In short | Levels |
|---|---|---|---|
| 1 Agentic Architecture & Orchestration (27%) | 1.1 | The agent loop: stop reasons, tool results, turn limits | [4](04-agents.md) |
| | 1.2 | Coordinator and subagents | [4](04-agents.md) |
| | 1.3 | Spawning subagents and giving them context | [4](04-agents.md), [5](05-claude-code.md) |
| | 1.4 | Multi-step workflows with rules enforced in code, and handoffs | [4](04-agents.md) |
| | 1.5 | Hooks that block tool calls or normalize tool results | [4](04-agents.md), [5](05-claude-code.md) |
| | 1.6 | Fixed or adaptive task decomposition | [4](04-agents.md) |
| | 1.7 | Sessions: resume and fork | [4](04-agents.md) |
| 2 Tool Design & MCP Integration (18%) | 2.1 | Tool descriptions that tell similar tools apart | [3](03-tools-and-mcp.md) |
| | 2.2 | Structured tool errors | [3](03-tools-and-mcp.md) |
| | 2.3 | Which agent gets which tools; `tool_choice` | [3](03-tools-and-mcp.md), [4](04-agents.md) |
| | 2.4 | MCP servers in Claude Code and in agents | [3](03-tools-and-mcp.md), [5](05-claude-code.md) |
| | 2.5 | Built-in tools: Read, Write, Edit, Bash, Grep, Glob | [5](05-claude-code.md) |
| 3 Claude Code Configuration & Workflows (20%) | 3.1 | `CLAUDE.md` hierarchy, scope and imports | [5](05-claude-code.md) |
| | 3.2 | Custom commands and skills | [5](05-claude-code.md) |
| | 3.3 | Path rules | [5](05-claude-code.md) |
| | 3.4 | Plan mode or direct execution | [5](05-claude-code.md) |
| | 3.5 | Iterating with examples, tests and interviews | [5](05-claude-code.md) |
| | 3.6 | Claude Code in CI/CD | [5](05-claude-code.md) |
| 4 Prompt Engineering & Structured Output (20%) | 4.1 | Explicit criteria against false positives | [5](05-claude-code.md) |
| | 4.2 | Few-shot examples | [2](02-api-and-structured-output.md) |
| | 4.3 | Structured output through tool use and JSON schemas | [2](02-api-and-structured-output.md) |
| | 4.4 | Validation, retry with feedback, and the limits of retry | [2](02-api-and-structured-output.md) |
| | 4.5 | Batch processing | [2](02-api-and-structured-output.md) |
| | 4.6 | Independent and multi-pass reviews | [5](05-claude-code.md) |
| 5 Context Management & Reliability (15%) | 5.1 | Keeping key facts through long conversations | [6](06-production.md) |
| | 5.2 | Escalation and ambiguity | [4](04-agents.md) |
| | 5.3 | Error propagation across agents | [4](04-agents.md) |
| | 5.4 | Context in large codebase exploration | [4](04-agents.md), [5](05-claude-code.md), [6](06-production.md) |
| | 5.5 | Human review and confidence calibration | [2](02-api-and-structured-output.md), [6](06-production.md) |
| | 5.6 | Provenance and uncertainty | [4](04-agents.md) |

## Scenario drills

| Exam scenario | Main domains | Practice here | Guide exercise |
|---|---|---|---|
| Customer support resolution agent | 1, 2, 5 | Levels 3 and 4 (Part A): the support desk | 1 |
| Code generation with Claude Code | 3, 5 | Level 5 | 2 |
| Multi-agent research system | 1, 2, 5 | Level 4 (Part B): the research coordinator | 4 |
| Developer productivity | 2, 3, 1 | Levels 4 (Part B) and 5: built-in tools, subagents, MCP | 2 |
| Claude Code in CI/CD | 3, 4 | Level 5: headless review | 2 |
| Structured data extraction | 4, 5 | Levels 2 and 6: extraction and evals | 3 |

Drill each scenario before the mock:

1. Describe the system in five lines: users, inputs, tools, outputs, and the number that defines success.
2. List the three failures that would hurt most, such as a wrong action, a silent error, a lost fact or a noisy
   review.
3. For each failure, name the control and where it lives: a hook, a schema, a tool error, an escalation rule, a
   review step or an eval.
4. Run the matching lab's tests, and explain your diff as if to the scenario's owner.

## Patterns that win scenario questions

- A rule that must always hold is enforced in code: a hook, a guard, a schema. "Tell the model" is the distractor.
- Fix the root cause in the right layer: a tool bug in the tool, a vague criterion in the prompt, a context
  problem in the architecture. A bigger model is rarely the answer.
- Measure: evals by segment and calibrated review beat self-reported confidence.
- Escalate on rules, with a summary that stands alone.
- Choose the smallest design that works: a workflow before an agent, one agent before many, few tools per role.

## Beyond the labs

The exam does not test cloud-specific configuration, but real projects depend on these choices, and the role
courses teach them:

- **Deployment path.** The Claude API directly, or Claude through Amazon Bedrock, Google Cloud or Microsoft
  Foundry. Features differ between paths, so check the ones you need before you promise them. A corporate proxy or
  an LLM gateway centralizes authentication, usage tracking and routing. Pin model versions on cloud providers.
- **Data.** Where data is processed and stored, how long it is kept, and who can read transcripts.
- **Delivery.** Qualify the use case, measure a baseline before the pilot, give the pilot go/no-go criteria, train
  champions, and plan for adoption risks.

## Out of scope

As of exam guide v1.0, the Architect exam leaves out: fine-tuning and training; model internals and safety-training
methods; embeddings and vector databases; computer use; vision; implementing streaming; rate limits, quotas and
pricing math; API authentication, billing, account management, OAuth and key rotation; cloud-provider
configuration; hosting MCP servers; language and framework details beyond tool and schema configuration;
benchmarks; tokenization details; and prompt caching beyond knowing it exists. Some of these, such as streaming,
vision and caching, are on the Developer exam.

## Mock exam

Twelve original questions in three scenarios, weighted like the blueprint. Aim for 10 or more.

### Scenario A — Fleet maintenance agent

A logistics company is building an agent that helps dispatchers keep 400 delivery vans on the road. It runs on
the Claude Agent SDK and reaches company systems through MCP tools: `get_vehicle`, `get_telemetry`,
`list_work_orders`, `create_work_order` and `ground_vehicle`. Telemetry comes from two vendors' MCP servers, which
the company cannot change.

**1.** *(D1)* Before adopting the SDK, the team prototyped the loop by hand on the Messages API. The loop stops as
soon as a response contains text. Sometimes Claude writes "Checking the telemetry now" and calls `get_telemetry`
in the same response, and the call never runs. What is the fix?

A. Keep the text check, and add a system prompt rule that Claude must never write text next to a tool call.
B. Set `tool_choice` to `any` on every request, so that each response is sure to contain a tool call to run.
C. Branch on `stop_reason`: on `tool_use`, run every tool call and send back all the results; stop on `end_turn`.
D. Stop only when a response holds text and no tool call; otherwise run the first tool call and continue.

<details><summary>Answer</summary>

**C.** A response can hold text and tool calls together, and `stop_reason` says which case you are in. A asks the
model to work around a bug in the loop, B means Claude can never finish with an answer, and D leaves the other tool
calls without results, which the API rejects.

</details>

**2.** *(D1)* One vendor reports odometers in miles with Unix timestamps; the other in kilometers with ISO 8601
dates. Now and then, the agent compares the two without converting and books a service too late. What is the most
reliable fix?

A. A section in the system prompt that explains both vendors' formats, with a worked conversion for each.
B. A `convert_units` tool, and an instruction to call it on every telemetry result before comparing values.
C. A nightly job that checks each booking against converted telemetry and flags late services to a dispatcher.
D. A `PostToolUse` hook that converts both vendors' results to kilometers and ISO 8601 before Claude sees them.

<details><summary>Answer</summary>

**D.** Code converts the same way every time, and since you cannot change the vendors' servers, the hook is the
closest point to the source. A and B still depend on Claude remembering to convert, and C finds the late services
after they are booked.

</details>

**3.** *(D2)* `create_work_order` fails in two ways: the garage has no free slot this week, or the garage system
times out. Both return the text "Error: failed", so the agent retries both or gives up on both. What should the
tool return?

A. A structured error with a category and a retry flag: the timeout is retryable, the full garage is not.
B. The same text, but only after retrying inside the tool with exponential backoff for up to a minute.
C. The garage system's raw error text and HTTP status code, so that Claude has every detail to decide.
D. An exception that stops the run and pages the on-call engineer, so that a person sees every failed booking.

<details><summary>Answer</summary>

**A.** The agent can only react well to failures it can tell apart, and the full-garage message can name the next
free slot. B wastes a minute on a full garage and still hides the cause, C leaves Claude to guess what each raw code
means, and D stops all work for a normal business case.

</details>

**4.** *(D1)* A manager asks: "Why did breakdowns in the north region rise 30% this quarter?" Nobody knows yet
where the answer lies. How should the agent organize the work?

A. A fixed pipeline for this kind of question: pull every breakdown in the region, group them by cause, write the
report.
B. Adaptively: map the data, form a few hypotheses, test them with subagents, and plan each step from what they find.
C. One agent that loads the quarter's telemetry and work orders for the region into its context and reads them all.
D. One subagent per van in the region, all in parallel, each reporting anything unusual in that van's history.

<details><summary>Answer</summary>

**B.** An open-ended investigation needs a plan that changes with the evidence. A fixed pipeline (A) suits
predictable tasks, such as a monthly inspection report, but cannot follow a lead. C overflows the context, and D
spends a lot without a hypothesis to test.

</details>

### Scenario B — Claude Code in a monorepo

A company with 30 developers adopts Claude Code in one monorepo: a Python API, a React app and Terraform. A GitHub
Actions job runs Claude Code on every pull request to review it.

**5.** *(D3)* A developer asks Claude for a function that parses the company's legacy date strings. After three
rounds of feedback in prose ("it still fails on some formats"), it still fails. What should the developer do?
*Pick two.*

A. Restate the requirement in more detail, and list the formats the function must support.
B. Give Claude three real input strings, each with the exact output expected.
C. Switch to plan mode, and ask Claude to design the parser again before it writes more code.
D. Write failing tests for those cases, and ask Claude to run them until they pass.

<details><summary>Answer</summary>

**B and D.** Concrete examples and a check Claude can run turn vague feedback into a target. A is still prose for
Claude to interpret, and C plans again without the examples Claude is missing.

</details>

**6.** *(D3)* After a developer pushes fixes to a pull request, the review job runs again. It posts all nine of its
earlier comments again, including those already fixed. What should change?

A. Delete the job's earlier comments before each run, so that the pull request shows only the latest findings.
B. Run the review once, when the pull request opens, and let developers ask for another review by hand.
C. Ask the job to be more selective, and to post at most three comments per run, the most severe first.
D. Give the job its earlier findings, and ask it to report only new issues and those that are still open.

<details><summary>Answer</summary>

**D.** With its earlier findings in context, the job can tell fixed, open and new issues apart. A loses the
discussion and still reposts open issues as new, B misses problems in later commits, and C hides real issues without
stopping the repeats.

</details>

**7.** *(D2)* Before renaming `charge_card()`, a developer asks Claude to find every place that calls it, in a
repository of 4,000 files. Which approach fits best?

A. Glob `**/*.py` to list the Python files, then Read each one and note the calls.
B. Read the files in `payments/`, where the function is defined, and follow their imports.
C. Grep for `charge_card` across the repository, then Read only the files that match.
D. Ask Claude to list the callers from the files it has already seen in this session.

<details><summary>Answer</summary>

**C.** Grep searches file contents, so it finds callers wherever they live. A fills the context with thousands of
files, B follows dependencies in the wrong direction and misses callers elsewhere, and D relies on whatever happens
to be in context.

</details>

**8.** *(D4)* The review job comments on missing docstrings and naming style in every pull request. Developers now
dismiss all its comments, including a real SQL injection last week. What should the team do? *Pick two.*

A. Rewrite the review criteria: report bugs and security issues, skip style and local conventions, and show a code
example for each severity.
B. Add "only report findings you are very confident about" to the prompt, with a confidence score per comment.
C. Turn off the style comments until their criteria are fixed, so that developers start trusting the job again.
D. Run the review twice, and post only the comments that both runs produce, to filter out random ones.

<details><summary>Answer</summary>

**A and C.** Explicit criteria raise precision, and switching off the noisy category wins back trust fast. B is too
vague to change what gets reported, and self-rated confidence is poorly calibrated. D keeps the style comments,
which appear in every run.

</details>

### Scenario C — Insurance claims intake

An insurer extracts data from claim files: emails, letters and form exports, already converted to text. Claude
fills a JSON schema through forced tool use. Downstream systems pay claims and look for fraud.

**9.** *(D4)* Validation retries an extraction up to five times. For claims where the customer never wrote a policy
number, all five retries fail, and these claims cause most of the retry cost. What should change?

A. Raise the limit to ten retries for claims without a policy number, so that more of them get through.
B. Retry only fixable errors such as formats; when the number is absent, accept null and send the claim to a person.
C. On each retry, tell Claude that every claim has a policy number and that it must read the document again.
D. Send claims that fail validation twice to a larger model, which reads long documents more carefully.

<details><summary>Answer</summary>

**B.** A retry can fix a format, not create a fact the document does not contain. A and D pay again for the same
failure, and C pushes Claude to invent a number.

</details>

**10.** *(D4)* A nightly batch of 10,000 claims returns 300 errored requests; 40 of them exceeded the context
window. What do you do? *Pick two.*

A. Resubmit the whole batch, so that all 10,000 results come from the same run.
B. Move the pipeline to synchronous calls, so that each error can be retried at once.
C. Resubmit only the failed requests, which you find by their `custom_id`.
D. Split the 40 oversized files into parts before you resubmit them.

<details><summary>Answer</summary>

**C and D.** Without D, the 40 large files fail the same way again. A pays again for 9,700 good results, and B
doubles the price of every request to fix 3% of them.

</details>

**11.** *(D5)* Claims that pass validation are now auto-accepted: 85% of the volume, with 98% accuracy overall in
last month's audit. How should the team keep checking quality?

A. Sample auto-accepted claims for human review in every document type and channel, and track accuracy per type
and field.
B. Stop reviewing auto-accepted claims, and investigate only those that customers or the fraud team dispute.
C. Review a random 1% of auto-accepted claims each week, and alert the team if accuracy drops below 98%.
D. Ask Claude to double-check each extraction in the same conversation, and send the claims it flags to a person.

<details><summary>Answer</summary>

**A.** 98% overall can hide a small document type at 70%. B waits for complaints, a uniform 1% sample (C) barely
touches rare types, and the conversation that produced an answer is a weak judge of it (D).

</details>

**12.** *(D5)* Some claim files hold 80 documents. The pipeline sends them one after another in a single
conversation. By document 50, it mixes up the claimant's details with a witness's. What is the best fix?

A. Move to a model with a larger context window, so that all 80 documents fit with room to spare.
B. Repeat the claimant's name, role and policy number in the conversation after every 10 documents, as a reminder.
C. Extract each document in a separate request with case facts your code keeps, and merge the results in code.
D. Every 20 documents, ask Claude to summarize the claim so far, and continue from that summary.

<details><summary>Answer</summary>

**C.** Small, separate requests stay focused, and facts kept by code do not drift. A, B and D keep one growing
context in which early details blur, and a summary can drop the very detail you need.

</details>

## Capstone

Write an architecture recommendation for a real use case from your work, or for one of the mock scenarios. Keep it
to three pages:

1. **Fit.** The problem, who has it, what it costs today, and why Claude, or why not.
2. **Baseline and success criteria.** Measure the current process first: time, error rate, cost.
3. **Design.** Workflow or agent, and its components. Tools and MCP servers, with their errors and permissions.
   What is enforced in code. When it escalates, and what the person receives.
4. **Deployment path.** Which platform, which features you depend on and whether that platform has them, data
   residency, a gateway or proxy, and pinned model versions.
5. **Quality.** The eval set by segment, the go/no-go thresholds, and review sampling after launch.
6. **Cost.** Per unit of work, and the levers: model tier, caching, batch.
7. **Pilot and adoption.** Scope, duration, champions, training, and what stops the pilot.
8. **Risks.** The top five, each with an owner and a mitigation.

✅ Done when: an engineer could build the first milestone without asking you a question, and a business owner can
decide yes or no from the first page.

## Readiness gate

Book the exam when all of these are true:

- The exercise tests of levels 2–6 pass on your branches.
- For each of the six scenarios, you can sketch the system and name its main controls in five minutes.
- You score 10/12 or more on the mock above, and you can explain the answers to the sample questions in the exam
  guide.
- You score 15/18 or more on the [self-assessment](README.md#self-assessment).

## Book the exam

Register from the [exam page](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification).
The policies are the same as for the Developer exam: see [Book the exam](07-developer-track.md#book-the-exam).
