# Level 5 — Claude Code

Goal: configure Claude Code for a team (memory, rules, skills, hooks, permissions, MCP) and run it headless in CI.

## Courses

- [Claude Code 101](https://anthropic-partners.skilljar.com/path/claude-developer/claude-code-101)
- [Claude Code in Action](https://anthropic-partners.skilljar.com/path/claude-developer/claude-code-in-action)
  ([public](https://anthropic.skilljar.com/claude-code-in-action))
- [Introduction to agent skills](https://anthropic-partners.skilljar.com/path/claude-developer/introduction-to-agent-skills)
  ([public](https://anthropic.skilljar.com/introduction-to-agent-skills))
- [Choosing the right effort level in Claude Code](https://anthropic-partners.skilljar.com/choosing-the-right-effort-level-in-claude-code)
- Docs: [memory](https://code.claude.com/docs/en/memory), [skills](https://code.claude.com/docs/en/skills),
  [subagents](https://code.claude.com/docs/en/sub-agents), [hooks](https://code.claude.com/docs/en/hooks),
  [settings](https://code.claude.com/docs/en/settings), [permissions](https://code.claude.com/docs/en/permissions),
  [MCP](https://code.claude.com/docs/en/mcp), [headless](https://code.claude.com/docs/en/headless),
  [GitHub Actions](https://code.claude.com/docs/en/github-actions),
  [GitLab CI/CD](https://code.claude.com/docs/en/gitlab-ci-cd),
  [best practices](https://code.claude.com/docs/en/best-practices),
  [CLI reference](https://code.claude.com/docs/en/cli-reference), [commands](https://code.claude.com/docs/en/commands),
  [checkpointing](https://code.claude.com/docs/en/checkpointing), [plugins](https://code.claude.com/docs/en/plugins/overview)

## Key ideas

- **Memory (`CLAUDE.md`), from the widest scope to the narrowest:**
  - managed policy, for the whole organization;
  - user `~/.claude/CLAUDE.md`, for you in every project;
  - project `./CLAUDE.md` or `./.claude/CLAUDE.md`, for the team, in git;
  - local `./CLAUDE.local.md`, for you in this project only; keep it out of git.

  A `CLAUDE.md` in a subdirectory loads when Claude works there. `@path/to/file` imports a file. `/init` drafts a
  `CLAUDE.md`, and `/memory` shows which files are loaded.
- **Path rules.** A file in `.claude/rules/` with `paths:` globs in its frontmatter loads only when Claude works on
  matching files. Use path rules for the conventions of one area, such as tests, migrations or one language, so
  the root `CLAUDE.md` stays short. A rule without `paths:` always loads.
- **Skills** are folders with a `SKILL.md` file (frontmatter and instructions) plus optional scripts and files.
  Claude loads a skill when its description matches the task, or you run it as `/name args`, and `$ARGUMENTS`
  receives the args. Project skills go in `.claude/skills/`, personal ones in `~/.claude/skills/`. Custom commands
  have been merged into skills, but `.claude/commands/*.md` still works. Useful fields:
  - `context: fork` runs the skill in a subagent. Its work stays out of your conversation, and it starts without
    your conversation's history.
  - `allowed-tools` pre-approves tools while the skill runs; `disallowed-tools` removes tools. Only
    `disallowed-tools` restricts.
  - `disable-model-invocation: true` means only you can start the skill. Use it for deploys, sends and anything
    else with side effects.
- **Subagents** live in `.claude/agents/*.md`, or in `~/.claude/agents/` for personal ones. Each one has a
  description that says when to use it, a system prompt, `tools` and `model`. They keep noisy work, such as broad
  searches or long test logs, out of the main context. Claude Code ships built-in ones too, such as Explore for
  read-only codebase search and Plan. Ask Claude to create a subagent, or write the file yourself.
- **Built-in tools.** Grep searches file contents, such as every caller of a function or an error message. Glob
  finds files by path pattern, such as `**/test_*.py`. Read loads a file, Write replaces it, and Edit changes a
  piece of text that must be unique in the file; when it is not unique, Read the file and Write it back. On
  unfamiliar code, Grep for the entry points and Read along the imports instead of reading every file first.
- **Hooks** are commands that run on events. They are set in the settings files and are deterministic, unlike
  instructions:
  - `PreToolUse` can block a call: exit code 2 blocks it.
  - `PostToolUse` runs after a tool, for example to format or test after each edit. Exit code 2 sends stderr to
    Claude.
  - Other events include `UserPromptSubmit`, `Stop` and `SessionStart`.
- **Settings and permissions.** Settings take precedence in this order, highest first:
  1. managed settings;
  2. the command line;
  3. `.claude/settings.local.json` (you);
  4. `.claude/settings.json` (the team, in git);
  5. `~/.claude/settings.json` (you, everywhere).

  Permission rules are `allow`, `ask` and `deny`, and `deny` wins. The modes are `default`, `acceptEdits`, `plan`,
  `auto`, `dontAsk` and `bypassPermissions`.
- **MCP servers.** `claude mcp add` uses the local scope by default: you, in this project, stored in
  `~/.claude.json`. `--scope user` means you, in every project, also in `~/.claude.json`. `--scope project` writes
  `.mcp.json` at the root, which the team commits and each person approves once. `.mcp.json` expands `${VAR}` and
  `${VAR:-default}`, so secrets stay in each person's environment. `/mcp` shows the servers and their status.
- **Plan mode or direct?** Plan mode (Shift+Tab, or `--permission-mode plan`) explores read-only and proposes a
  plan before any edit. Use it for changes across many files, unfamiliar code, or when several designs are
  possible. Work directly on small, clear, well-scoped fixes.
- **Context is your budget.** `/context` shows what fills it. `/compact` summarizes the conversation, and you can
  say what to keep. `/clear` starts fresh between unrelated tasks. Subagents explore without filling your context,
  and `/rewind` restores code and conversation to a checkpoint. Effort trades thoroughness for speed and tokens:
  raise it with `/effort` for hard problems, and lower it for routine edits.
- **Iterate with evidence.** Give Claude a way to check its own work: tests, a script or a screenshot. Show two or
  three concrete input and output examples, and paste the exact failing test. Send problems that interact in one
  message, and fix independent ones one at a time. When requirements are unclear, ask Claude to interview you
  first.
- **Headless and CI.** `claude -p "prompt"` runs once and exits; it is the mode for scripts and CI. Useful flags:
  - `--output-format json` gives a parseable result. Add `--json-schema '<schema>'` to get it in
    `structured_output`.
  - `--allowedTools` pre-approves exactly what the job needs.
  - `--max-turns` and `--max-budget-usd` cap the run.
  - `--append-system-prompt` adds rules for this job.

  On GitHub, use `anthropics/claude-code-action@v1`; GitLab CI/CD is supported too.
- **Reviews developers trust.**
  - Write explicit criteria: what to report (bugs, security) and what to skip (style, local conventions), with a
    code example for each severity. "Be conservative" or "only report what you are sure of" does not raise
    precision.
  - One noisy category teaches developers to ignore the useful ones. Switch it off while you fix its criteria.
  - Review with a fresh instance: the session that wrote the code is a weaker reviewer of it.
  - Split big reviews: one pass per file for local issues, then one pass across files for how they fit together.
- **Plugins** bundle skills, agents, hooks and MCP servers so that a team installs them in one step (`/plugin`).

| Exam guide v1.0 says | Current docs say |
|---|---|
| Subagents are spawned with the `Task` tool | It is the `Agent` tool since Claude Code 2.1.63 |
| A skill's `allowed-tools` restricts its tools | `allowed-tools` pre-approves tools; `disallowed-tools` removes them |
| Custom commands live in `.claude/commands/` | Commands were merged into skills, and `.claude/commands/` still works |

Expect the guide's wording on the exam; the concepts are the same.

## Rules of thumb the exams reward

- Team conventions → the project `CLAUDE.md` or `.claude/rules/`, in git. Personal preferences →
  `~/.claude/CLAUDE.md` or `CLAUDE.local.md`.
- Conventions for one area → a path rule, not a longer root `CLAUDE.md`.
- A repeatable procedure → a skill. Noisy → `context: fork`. Side effects → `disable-model-invocation: true`.
- Must happen after every edit → a hook, not an instruction.
- A shared MCP server → `.mcp.json` with `${VAR}` for secrets. A personal one → user scope.
- A big or ambiguous change → plan mode. A small, clear one → work directly.
- CI → `-p`, JSON output with a schema, only the tools the job needs, and capped turns.
- Too many false positives → explicit report and skip criteria, not "be conservative".

## Exercise

Branch `ex/5-claude-code`. This level configures the repository itself: create the files at the **repository root**,
not in `labs/`.

1. From `labs/`, run `uv run pytest -m exercise -k level5`.
2. Create `.claude/rules/<name>.md`: a rule for the lab code, with `paths:` matching `labs/**/*.py`. Give it two or
   three lines the code must respect, for example "model IDs come from `CLAUDE_MODEL`" and "tests stay offline".
3. Create `.claude/skills/review-lab/SKILL.md`: a skill that reviews one level's work, run as `/review-lab 3`. It
   needs a name, a description, `context: fork`, and tool limits: it may read and run the tests, and must never
   edit.
4. Create `.claude/settings.json` with:
   - a `PostToolUse` hook on `Edit|Write` that runs the offline tests and exits with code 2 when they fail, so
     Claude sees the failure;
   - a `deny` rule for reading `.env` files.
5. Create `.mcp.json` with the support-desk server (`uv run --directory labs python -m support_desk.server`), and
   pass `PAYMENTS_DOWN` through `${...}` expansion.
6. If you have Claude Code, open it at the repository root. Run `/memory`, `/mcp` and `/review-lab 3`. Then try a
   headless run:

   ```powershell
   claude -p "List the lab levels whose exercise tests fail, one cause each." --output-format json --allowedTools "Read" "Bash(uv run *)" --max-turns 10
   ```

✅ Done when: `-k level5` is green, and a teammate who clones the repo gets the rule, the skill, the hook and the MCP
server without extra setup. Approving the project MCP server once is the only step.

## Check yourself

**1.** Where does each instruction go?
- (a) The team rule "all SQL goes through the repository layer".
- (b) Your preference for short answers, in every project.
- (c) The port your local test database uses, for this repository only.

<details><summary>Answer</summary>

(a) The project `CLAUDE.md` or a file in `.claude/rules/`, committed. (b) `~/.claude/CLAUDE.md`.
(c) `CLAUDE.local.md`, kept out of git.

</details>

**2.** A `CLAUDE.md` has grown to 900 lines: deployment runbooks, conventions for six services and a style guide.
`/context` shows it takes a large share of every session. What is the best fix?

A. Move the whole file to `~/.claude/CLAUDE.md`, so it stops cluttering the repository.
B. Split it into smaller files and `@import` each one from `CLAUDE.md`, so every file stays short.
C. Keep the essentials in it; move service conventions to path rules and runbooks to skills.
D. Run `/compact` more often, so the file takes a smaller share of each session.

<details><summary>Answer</summary>

**C.** Path rules load only for matching files, and skills load only when needed. A takes the rules away from the
team, imports (B) still load in full at launch, and D cannot shrink a file that loads with every session.

</details>

**3.** Your `/audit-deps` skill reads dozens of lockfiles, and its output floods the conversation. What do you
change?

A. Add `context: fork`, so the skill runs in a subagent and returns a summary.
B. Add `disable-model-invocation: true`, so only you can start the skill.
C. Add `allowed-tools: Read`, so the skill can only read the lockfiles.
D. Move the skill to `~/.claude/skills/`, so it stays out of the project.

<details><summary>Answer</summary>

**A.** B controls who can start the skill, C pre-approves a tool rather than restricting anything, and D changes
who has the skill. None of them moves the noise out of your context.

</details>

**4.** A CI job must review each pull request and post findings that a script can parse. Which run fits best?

A. `claude -p "Review pr.diff" --max-turns 5`, then parse the findings out of the text with regular expressions.
B. `claude --continue -p "Review pr.diff" --output-format json`, so the reviewer keeps the last run's context.
C. `claude -p "Review pr.diff" --output-format json --permission-mode bypassPermissions --max-turns 5`
D. `claude -p "Review pr.diff" --output-format json --json-schema '<schema>' --allowedTools "Read" --max-turns 5`

<details><summary>Answer</summary>

**D.** It returns JSON that matches a schema, with only the tool it needs and capped turns. A breaks when the
wording changes, C grants far more than a review needs, and B brings in stale context instead of a fresh
reviewer.

</details>

**5.** Which two of these tasks deserve plan mode?

A. Move every API handler from callbacks to async/await, across 40 files.
B. Rename a variable in one file.
C. Add caching to an unfamiliar service where several designs are possible.
D. Fix a typo in the README.

<details><summary>Answer</summary>

**A and C.** Both are large or open-ended, so agreeing on a plan first is cheaper than undoing edits. B and D are
small, clear changes to make directly.

</details>

**6.** Your team shares a GitHub MCP server, and each developer has a personal token. How do you set it up?

A. Commit `.mcp.json` with one shared team token, and rotate that token every month.
B. Commit `.mcp.json` with `"Authorization": "Bearer ${GITHUB_TOKEN}"`; each developer sets `GITHUB_TOKEN`.
C. Ask each developer to add the server with `claude mcp add --scope user`, each with their own token.
D. Keep each token in `CLAUDE.local.md`, which stays out of git, and tell Claude to use it from there.

<details><summary>Answer</summary>

**B.** One shared definition, and every secret stays in its owner's environment. A leaks a secret into git, D puts
a secret into the model's context (memory files are instructions, not configuration), and C works but leaves
everyone with a different setup.

</details>
