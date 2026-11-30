# Level 4 — Agents

Goal: run an agent loop you control, enforce rules in code, and split work across subagents without losing facts
or their sources.

## Courses

- [Introduction to subagents](https://anthropic-partners.skilljar.com/path/claude-developer/introduction-to-subagents)
  ([public](https://anthropic.skilljar.com/introduction-to-subagents))
- [Building with the Claude API](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api), modules
  "Tool use with Claude" and "Agents and workflows" ([public](https://anthropic.skilljar.com/claude-with-the-anthropic-api))
- Docs: [how tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview),
  [tool runner](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner),
  [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview),
  [subagents in the SDK](https://code.claude.com/docs/en/agent-sdk/subagents),
  [SDK hooks](https://code.claude.com/docs/en/agent-sdk/hooks),
  [sessions](https://code.claude.com/docs/en/agent-sdk/sessions),
  [SDK permissions](https://code.claude.com/docs/en/agent-sdk/permissions),
  [Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview)
- Read: [Building effective agents](https://www.anthropic.com/research/building-effective-agents),
  [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)

## Key ideas: one agent

- **The loop.** Send messages and tools. While `stop_reason` is `tool_use`:
  1. Append Claude's reply unchanged.
  2. Run every `tool_use` block.
  3. Send all the results back in **one** user message, one `tool_result` per `tool_use_id`.
  4. Call again.

  Stop on `end_turn`, cap the number of turns, and handle the other stop reasons (Level 2). The SDKs' tool runner
  and the Agent SDK run this loop for you. Write it by hand once so you know what they do.
- **Workflow or agent?** In a workflow, code decides the steps: chaining, routing, parallel calls,
  orchestrator–workers, evaluator–optimizer. In an agent, the model picks its next step and tool. Workflows are
  cheaper, faster and easier to test. Use an agent only when the steps cannot be known in advance.
- **Prompts ask, code enforces.** Some things must always or never happen: verify the customer before a refund,
  cap the amount, forbid a command. Enforce them in code that runs before the tool: the `Guard` in this lab, or a
  `PreToolUse` hook in Claude Code or the Agent SDK. Return the refusal as a structured error, so Claude can adapt,
  for example by escalating.
- **Escalate on rules, not on feelings.** Hand off when policy forbids acting, when the policy does not cover the
  case, when the customer asks for a person, or when the agent cannot make progress. Do not escalate on tone alone,
  and do not trust the model's self-rated confidence. The handoff summary must stand alone: the human sees nothing
  else.
- **Where the loop runs.** Options:
  - Your own code on the Messages API: full control.
  - The Claude Agent SDK: Claude Code's loop, tools, context management, hooks and subagents as a Python or
    TypeScript library.
  - A framework such as Strands Agents, LangGraph or PydanticAI.
  - Claude Managed Agents (beta): a hosted harness for long-running, asynchronous work. Anthropic hosts it, or you
    self-host it. Its sessions are stateful and persist until you delete them, so only the self-hosted version is
    eligible for zero data retention.

## Key ideas: many agents

- **Coordinator and subagents.** The coordinator splits the task, delegates through the `Agent` tool and combines
  the answers. (The `Agent` tool was called `Task` before Claude Code 2.1.63, and exam guide v1.0 still uses
  `Task`.) Each subagent works in its own context window and returns only its final message, so the coordinator's
  context stays small. To run independent subtasks in parallel, emit several `Agent` calls in one response. Give
  the coordinator a goal and a quality bar, not a step-by-step script, so subagents can adapt.
- **Subagents start blank.** A subagent sees its own system prompt and the prompt the coordinator writes, not the
  coordinator's conversation. Put the goal, the scope, the files, the constraints and the findings it needs into
  that prompt. Pass findings as structured data that keeps the content apart from its source, so attribution
  survives.
- **Scope tools per role.** In an `AgentDefinition`, `tools` lists what the subagent can use. Give it the fewest:
  a searcher reads and does not write. In `ClaudeAgentOptions`:
  - `tools` sets which tools exist;
  - `allowed_tools` only skips the permission prompt;
  - `disallowed_tools` removes tools.

  An empty `tools` list does not mean "no tools": the subagent fails to launch.
- **Decompose to fit the task.** When the steps are predictable, such as a review with known aspects, chain fixed
  steps. When the task is open-ended, such as adding tests to a legacy codebase, map it first, plan the
  highest-impact work, and adapt the plan as you learn. Either way, a split that is too narrow leaves parts of the
  question unanswered: have the coordinator check the results against the question and report the gaps.
- **Keep provenance end to end.** Every finding carries its claim, value, source, excerpt and date. When sources
  disagree, keep both values with their sources and flag the conflict. Never average them or silently pick one.
  Merging is deterministic, so do it in code.
- **Failures travel as data.** A subagent first recovers what it can locally, for example by retrying a transient
  error. What it cannot fix, it returns as data: what it tried, what failed and any partial results. The
  coordinator can then retry, re-route or report a gap. Do not swallow the failure, and do not abort the whole run.
  For long runs, record progress in a manifest file, so that a crashed run resumes where it stopped.
- **Hooks.** In the SDK, hooks are callbacks, for example
  `hooks={"PreToolUse": [HookMatcher(matcher="Bash", hooks=[check])]}`, where `check` returns
  `permissionDecision: "deny"` and a reason. `PostToolUse` runs after the tool. It can audit the call, add context,
  or replace what Claude sees (`updatedToolOutput`), for example to normalize date formats across tools. It cannot
  undo the call; only `PreToolUse` can prevent it.
- **Sessions.** In the SDK:
  - `resume=<session_id>` continues a session;
  - `resume` plus `fork_session=True` branches a copy, so you can try another approach and keep the original;
  - `continue_conversation=True` resumes the most recent session.

  In the CLI: `claude --continue`, `claude --resume <id> --fork-session`, and `claude -n <name>` to name a session
  so you can resume it by name. A resumed session does not know about files that changed in the meantime: tell it,
  or start a new session from a summary.

## Rules of thumb the exams reward

- Must never happen → a hook or guard in code, not a louder prompt.
- Predictable steps → a workflow. Open-ended → an agent. Start with the simplest design that works.
- N `tool_use` blocks in one turn → one user message with N `tool_result` blocks.
- A subagent's prompt carries everything it needs: it cannot see your conversation.
- The fewest tools per subagent. The coordinator delegates; it does not do the work itself.
- Sources conflict → keep both values and both sources, and flag the conflict.
- Escalate on policy and on explicit requests, with a handoff summary that stands alone.

## Exercise

### Part A: the loop and the guard

Branch from your Level 3 work, so the live run has `escalate_to_human`:
`git switch -c ex/4-agent ex/3-tools`. The code is in [`labs/support_desk/agent.py`](../labs/support_desk/agent.py).

1. Run `uv run pytest -m exercise -k "level4 and not level4b"`.
2. Write `Guard.observe` so it remembers the verified customer and their orders. Write `Guard.check` so it blocks
   `issue_refund` with a `permission` error in three cases:
   - no customer is verified;
   - the order is not theirs;
   - the amount is above the limit. Here the message tells Claude to call `escalate_to_human`.
3. Write `run_agent` as its docstring says:
   - all of a turn's results go in one message;
   - blocked or failed calls get `is_error`;
   - reaching `max_turns` raises `RuntimeError`.
4. Optional live run, costing a few cents. Set the variables first (see the [labs README](../labs/README.md)):

   ```powershell
   uv run python -m support_desk.agent "I'm bilal@example.com. The tent from ORD-1003 is torn, please refund the 640.00."
   ```

   The guard blocks the refund, and Claude should open a ticket and give you its id.

✅ Done when: the part A tests are green, and you can point to the line of code that stops a 640.00 refund. It is a
line of code, not a sentence of the prompt.

### Part B: coordinator and subagents

Branch `ex/4b-research`. The code is in [`labs/research/coordinator.py`](../labs/research/coordinator.py), and the
notes are in [`labs/data/research/`](../labs/data/research/).

1. Run `uv run pytest -m exercise -k level4b`.
2. Fill `COORDINATOR_TOOLS`. The coordinator can delegate; it cannot write files or run commands.
3. Fill `SUBAGENTS` with a `searcher` and a `synthesizer`. Each has a description, a prompt and the fewest
   read-only tools. The synthesizer keeps the source of every finding.
4. Write `merge_findings`. Group by claim, keep every value with its sorted sources, and flag conflicts.
5. Optional live run: `uv sync --group agents`, then `uv run --group agents python -m research.coordinator`. The
   notes disagree on the 2025 trip count: check that the report shows both values.

✅ Done when: `-k level4b` is green, and you can explain why `merge_findings` is code and not a line in the
synthesizer's prompt.

## Check yourself

**1.** A DevOps agent runs shell commands, and it must never run `terraform destroy`. What do you rely on?

A. "NEVER run terraform destroy" in capitals, at the top of the system prompt and again at the end.
B. A second model that reviews each session's transcript afterwards and alerts the team.
C. Temperature 0, so the agent behaves the same way on every run and never improvises.
D. A `PreToolUse` hook that blocks Bash commands containing `terraform destroy` and tells Claude why.

<details><summary>Answer</summary>

**D.** Only code that runs before the tool is a guarantee. A and C make it less likely at best, and B finds the
damage after it is done.

</details>

**2.** Claude's reply holds two `tool_use` blocks, `a` and `b`. What do you send next?

A. One user message with two `tool_result` blocks, for `a` and `b`.
B. Two user messages, one `tool_result` each, in the order of the calls.
C. Only the result of `a`; Claude will ask for `b` on the next turn.
D. One user message with a text block that summarizes both results.

<details><summary>Answer</summary>

**A.** Each `tool_use` needs its `tool_result`, matched by `tool_use_id`, in the very next user message. C and D
leave a call without a result, which the API rejects. B is the documented mistake: separate messages "teach"
Claude to stop making parallel calls.

</details>

**3.** Your coordinator delegates "check the 2025 figures" to a subagent. The subagent asks which city and which
files, then guesses. What went wrong?

<details><summary>Answer</summary>

The subagent cannot see the coordinator's conversation. The delegation prompt must carry the question, the scope
(city and year), the files and the findings the subagent needs.

</details>

**4.** In the support desk, which two of these should trigger `escalate_to_human`?

A. The customer is angry, but the request is within policy.
B. The customer asks to talk to a person.
C. Claude rates its own confidence at 6/10.
D. A refund of 640.00 when the auto-refund limit is 200.00.

<details><summary>Answer</summary>

**B and D.** An explicit request and a policy limit are clear rules. Resolve A within policy, and escalate if the
customer then asks for a person. Self-rated confidence (C) is not a reliable signal.

</details>

**5.** Every incoming invoice goes through the same steps: extract it, validate it, post it to the ledger. Should
this be an agent or a workflow?

<details><summary>Answer</summary>

A workflow: prompt chaining with a validation gate in code. The steps are known in advance, so a workflow is
cheaper, faster and easier to test. An agent pays off only when the next step depends on what it discovers.

</details>

**6.** A city report says "1.2 million trips", and an operator blog says "1.5 million rides" for the same year.
What should the final report say?

A. 1.35 million, the average of the two, with both sources cited.
B. 1.5 million, because the operator blog is the more recent source.
C. Both values, each with its source and date, flagged as a conflict.
D. 1.2 million, because an official city report outranks a blog.

<details><summary>Answer</summary>

**C.** The reader decides with the evidence in front of them, and "trips" and "rides" may not even count the same
thing. A invents a number that no source gives, and B and D silently drop evidence.

</details>

**7.** Halfway through a long session, you want to try two different fixes from the same point without losing
either. How?

A. Run `/clear` before each attempt, then explain the problem again from memory.
B. Resume it with `--fork-session` once per fix (SDK: `resume` plus `fork_session=True`).
C. Keep going in the same session, and revert the files by hand between the two tries.
D. Run `/compact`, then start two new sessions and paste the summary into each one.

<details><summary>Answer</summary>

**B.** Each fork starts with the full history and gets its own session ID, and the original stays untouched. A and
D lose detail, and C mixes both attempts into one history.

</details>
