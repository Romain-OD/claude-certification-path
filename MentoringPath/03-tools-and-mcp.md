# Level 3 — Tools & MCP

Goal: design tools that Claude chooses correctly and recovers from, and expose them to any client through MCP.

## Courses

- [Introduction to Model Context Protocol](https://anthropic-partners.skilljar.com/path/claude-developer/introduction-to-model-context-protocol)
  ([public](https://anthropic.skilljar.com/introduction-to-model-context-protocol))
- [MCP: Advanced Topics](https://anthropic-partners.skilljar.com/model-context-protocol-advanced-topics)
  ([public](https://anthropic.skilljar.com/model-context-protocol-advanced-topics))
- Docs: [define tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools),
  [handle tool calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls),
  [parallel tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use),
  [MCP introduction](https://modelcontextprotocol.io/docs/getting-started/intro),
  [MCP connector](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector),
  [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- Read: [Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents)

## Key ideas

- **A tool is a name, a description and an input schema.** Claude chooses tools by reading descriptions: a
  description is a prompt. Say what the tool does, when to use it and when not to, the input format with an
  example, what it returns, and what its errors mean.
- **Overlap confuses selection.** Two tools that sound alike get mixed up. Make each one distinct, or merge them.
- **`tool_choice`**: `auto` (default), `any` (must call some tool), `tool` (must call this one), `none`. Some newer
  models accept only `auto` and `none` ([forcing tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#forcing-tool-use)).
- **Results go back as `tool_result` blocks** with the matching `tool_use_id`, and `is_error: true` on failure.
- **Errors are data.** Give each one a category Claude can act on: *validation* (fix the input), *business* (the
  policy says no: explain it), *permission* (escalate), *transient* (retry later), and say whether a retry can help.
  An unhandled exception reaches Claude as a generic message it can do nothing with.
- **No result is not an error.** A valid query that matches nothing is a successful, empty answer. Reserve
  `is_error` for calls that could not run.
- **MCP** is an open protocol: a server exposes **tools** (the model calls them), **resources** (data the app
  loads, such as a policy or a catalog) and **prompts** (templates the user picks) to any client: Claude Code,
  Claude Desktop, your own app or the API's MCP connector. Transports: stdio for a local process, Streamable HTTP
  for a remote server.
- **Client or server tools.** Your code runs client tools and sends back the results. Anthropic runs server tools,
  such as web search, and their results arrive in the same response.
- **Built-in, custom or MCP?** Use a built-in tool when one does the job. Write a custom tool for logic that lives
  in one app. Build an MCP server when several apps or teams need the capability, with its own life cycle and owner.

## Rules of thumb the exams reward

- Wrong tool chosen → fix the descriptions first, before prompt rules or a bigger model.
- Every error says its category, whether to retry, and the next step. Never a stack trace.
- Empty results are successes; failures are `is_error`.
- Give each agent the fewest tools its job needs: fewer choices, fewer mistakes.
- Shared across apps → MCP server. One app → custom tool. Already exists → built-in tool.

## Exercise

Branch `ex/3-tools`. The server is [`labs/support_desk/server.py`](../labs/support_desk/server.py).

1. `uv run pytest -m exercise -k level3` and read the failures.
2. Rewrite the description of `get_order`: id format, what it returns, when to use it. For an unknown id, return
   `tool_error("validation", ...)` instead of raising.
3. Add an `escalate_to_human(customer_id, reason, summary)` tool. It stores the case in `store["escalations"]` and
   returns a ticket id. Its description says when to escalate, and that the summary must stand alone: the human
   sees nothing else.
4. Optional: open the MCP Inspector (see the [labs README](../labs/README.md)) and call your tools by hand. Restart it
   with `PAYMENTS_DOWN=1` and call `issue_refund`.

✅ Done when: `-k level3` is green, and the descriptions alone tell Claude which tool to call first and what to do
with each error.

## Check yourself

**1.** Which description helps Claude use `get_shipment` best?

A. "Calls the ShipTrack v2 REST API with three retries and a 5-second timeout, caches answers in Redis for 10
minutes, and writes every call to the audit log for the compliance team."
B. "Use for anything about orders, shipments, deliveries, returns or refunds. Pass whatever id, number or reference
the customer gives you, and the tool works out the rest."
C. "Look up a parcel by carrier tracking number, like '1Z999AA10123456784', not an order id ('ORD-1001').
Returns {status, carrier, eta, last_scan}. For order details, use get_order."
D. "IMPORTANT!!! ALWAYS call this tool FIRST for ANY question that mentions a delivery, a parcel or a package,
even when you think you already know the answer from earlier."

<details><summary>Answer</summary>

**C.** It gives the input format with an example, the output, and the boundary with the neighboring tool. A is
long but describes the implementation, which does not tell Claude when to call the tool or what to pass. B overlaps
every other tool and invites the wrong id, and D shouts but does not inform, so it over-triggers.

</details>

**2.** A tool throws when the database times out. Claude sees a generic error and tells the customer the order does
not exist. What should the tool return?

<details><summary>Answer</summary>

A structured error: category *transient*, retryable, with a message such as "Order service unavailable, retry
shortly". Claude can then retry or tell the customer to try again later, instead of guessing "not found".

</details>

**3.** `list_orders(customer_id, since)` finds no orders for a valid customer. A colleague wants to return
`is_error: true` with "No orders found". Good idea?

<details><summary>Answer</summary>

No. The query succeeded: return an empty list. Flagging it as an error makes Claude retry or report a failure that
did not happen. Errors are for calls that could not run or got invalid input.

</details>

**4.** An agent has 18 tools and often picks the wrong one. What is the best first step?

A. Give each agent or subagent only the tools its role needs, and merge the tools that overlap.
B. Switch to the largest model tier, which is better at choosing among many similar tools.
C. Paste a table of all 18 tools, and when to use each one, into the system prompt.
D. Set `tool_choice` to `any`, so Claude has to call a tool on every turn instead of guessing.

<details><summary>Answer</summary>

**A.** Fewer, distinct tools per role is the strongest lever on selection. B costs more and leaves the overlap in
place, C repeats what descriptions should already say and costs context on every call, and D forces a tool call
but does not help choose the right one.

</details>

**5.** Which MCP primitive fits each one: (a) the refund policy your app loads into context, (b) issuing a refund,
(c) a "summarize this ticket" template users pick from a menu?

<details><summary>Answer</summary>

(a) a resource, (b) a tool, (c) a prompt.

</details>
