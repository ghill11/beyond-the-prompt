# Context habits

The context window is everything the model can see at once: its instructions, your conversation, every file it has read, and every command's output. It's a budget. Spend it on the work, not on clutter.

## What's in the window before you type anything

- The system prompt, and the definitions of every tool, including every tool from every MCP server you've connected
- Your instruction files: `~/.claude/CLAUDE.md`, the project's `CLAUDE.md`, and any rules that apply
- Memory that Claude Code saved automatically
- The name and description of every skill

After that, everything adds up: each message, each file read, each command's output, and each summary a subagent hands back.

**Check your baseline:** start a fresh session and run `/context` before typing anything. If a large share of the window is already gone, prune: disconnect MCP servers you don't use, trim instruction files, and remove skills you never call.

## Why it matters

Models get worse at using what's in the window as the window fills.

- Liu et al., "Lost in the Middle" (2023): models use information at the start and end of a long context better than information in the middle.
- Chroma, "Context Rot" (2025): performance drops as input grows, even on simple tasks.
- A common rule of thumb says to be careful past about 40% of the window. That's practitioner opinion, not a measured threshold, but it's a sensible point to check what you're carrying.

## Ten habits

| Habit | In Claude Code | When |
| --- | --- | --- |
| Start clean | `/clear` | Between unrelated tasks. A fresh window beats a crowded one. |
| Check the budget | `/context` | At the start, and whenever answers start getting worse |
| Summarize on purpose | `/compact` (optionally followed by what to keep) | At milestones, such as after the data model and before the UI. Claude Code compacts on its own only when the window is full, which is later than you want. |
| Back out of a dead end | Esc Esc, or `/rewind` | When an approach failed. Go back to before it, so the dead end leaves the window, instead of arguing your way out. |
| Ask on the side | `/btw` followed by the question | A quick question that shouldn't become part of the main thread. It's answered without tools and kept out of the history. |
| Run what you already know | `!` followed by the command, such as `!git status` | Commands you'd type yourself. No reasoning is spent, but the output still lands in the window, so watch for secrets. |
| Plan before you build | Shift+Tab to plan mode, Ctrl+G to edit the plan | Before any larger change. Fixing a plan is cheaper than fixing code. |
| Delegate the reading | Subagents | Searching or reading widely. The subagent's window fills up, and only its summary comes back to yours. |
| Keep memory honest | `/memory` | Now and then. Delete what's wrong, and promote what's right into `CLAUDE.md`. |
| Watch the gauge | `/statusline` | Once. Ask for the model and context percentage, and you'll see them all the time. |

## Keep instruction files lean

Instruction files load into every session, so every line costs something every time. Ask three questions of each line:

1. **Is it needed on every task?** Keep it.
2. **Is it needed only sometimes?** Move it to a skill, or to a rule in `.claude/rules/` that applies only to matching files.
3. **Could the agent work it out from the code?** Delete it. A written copy of your folder layout will drift from the real one.

Claude Code can run this check for you: `/doctor prompt-audit` looks through your instruction files for stale or conflicting content, and changes nothing until you approve.

## Don't repeat yourself: `@` imports

Write `@docs/api-schema.md` in `CLAUDE.md` instead of pasting the schema in. There's then one source of truth, so the README and `CLAUDE.md` can't drift apart.

**The catch:** an imported file loads at launch, together with the file that imports it. Imports fix duplication, not size. Anthropic's docs recommend keeping each `CLAUDE.md` under 200 lines. A 50-line file that imports 400 lines is a 450-line file.

To mention a path without importing it, wrap it in backticks: `` `@README` `` stays plain text.

## Progressive disclosure: load it when it's needed

The idea comes from interface design: show only what's needed now, and reveal the rest on demand. For an agent's instructions, there are five layers:

| When it loads | How | Use it for |
| --- | --- | --- |
| Every session | The root `CLAUDE.md`, plus everything it imports | A short index: what the project is, the few rules that apply to every task, and where to find the rest |
| When the agent touches matching files | `.claude/rules/*.md` with `paths:` in the frontmatter, and `CLAUDE.md` files in subfolders | Conventions for one language or one part of the codebase |
| When the task calls for it | Skills: the name and description are always loaded, `SKILL.md` loads when the skill is used, and bundled files load when they're read | Procedures you need sometimes, such as deploying, releasing or running the performance tests |
| When the agent decides to look | A pointer in plain words: "Before changing the deploy script, read `docs/deploy.md`." | Reference material the agent needs now and then. Say when to read it, because the agent decides whether to open it. |
| Never, in this window | Subagents, which read in their own window and return a summary | Wide searches and exploration |

A path-scoped rule is an ordinary Markdown file with a `paths:` list at the top:

```markdown
---
paths:
  - "src/**/*.py"
---

# Python conventions

- Type hints on every public function.
- Tests go in tests/, named test_<module>.py.
```

The more you move down that table, the less every session has to carry. To see it done to a real project, with measured numbers, try the [before-and-after demo](../demos/claude-md-split/).

## Signs the context is the problem

- It repeats a mistake you already corrected.
- It forgets a decision made earlier in the session.
- It's stuck in trial and error, trying variations of the same failing fix.
- Its answers drift away from your project's conventions.

When you see these, don't push harder. Rewind past the bad turn, compact with a note about what matters, or clear and restart with a short summary.

## Writing a skill

A skill is know-how in a folder, which the agent loads only when a task calls for it. It suits a procedure you need sometimes, not always: a release checklist, a report format, or the prompt you keep pasting.

### What's in the folder

```
.claude/skills/release/
  SKILL.md      a name and a description at the top, the steps below
  deploy.md     a runbook, read only when the steps send the agent to it
  scripts/      optional: code the agent runs instead of reading
```

Put a project's skills in `.claude/skills/<name>/` and commit them. Put your own, for every project, in `~/.claude/skills/<name>/`.

### It loads in three steps

| Step | What loads | When |
| --- | --- | --- |
| 1 | The name and description | Every session. In the demo, about 50 tokens. |
| 2 | The rest of `SKILL.md` | When a task matches the description, or when you type the skill's name, such as `/release` |
| 3 | Bundled files, such as `deploy.md` | Only when the steps send the agent to them |

Keep `SKILL.md` short, under 500 lines, and move long reference material into files beside it.

### Write the description as a trigger

The description is the only part the agent sees when it decides whether to use the skill. Write it like a trigger: what the skill does, then "Use when..." with the words people actually say.

| Weak | Strong |
| --- | --- |
| `Release helper.` | `Release a new version of Riverbend Reports, and deploy it to the reports server. Use when asked to release, tag, ship or deploy.` |

- **Put the main use first.** Long descriptions get cut short in the listing, and with many skills some lose their description altogether.
- **If it never triggers,** add the words people use when they ask for it.
- **If it triggers too often,** make it more specific.
- **If it has side effects,** such as deploying or sending a message, add `disable-model-invocation: true`. Then it runs only when you type `/name`.

### From a pasted prompt to a skill

Say you paste this before every commit:

> Review my uncommitted changes. List bugs first, then style. Quote the line for each one. Don't edit anything.

Save it as `.claude/skills/review-changes/SKILL.md`:

```markdown
---
name: review-changes
description: Review uncommitted changes for bugs, then style. Use when asked to review, check or look over changes before a commit.
---

# Review changes

1. Run `git diff HEAD` to see the uncommitted changes.
2. List bugs first, then style problems.
3. For each one, quote the line and say why it matters.
4. Don't edit any files. Suggest fixes only.
```

Now "look over my changes before I commit" loads it, and so does `/review-changes`. Until then, only its description is loaded. Type `/` to check that it's listed.

To test a description more thoroughly, the `skill-creator` plugin writes requests that should and shouldn't trigger the skill, and measures how often it does.

### A skill is still a request

`SKILL.md` is instructions, and the model weighs them like any other. It can skip a step. Two ways to firm that up:

- **Bundle a script.** A script does the same thing every time. Have the steps say "Run `python ${CLAUDE_SKILL_DIR}/scripts/check.py`." The variable keeps the path working wherever the skill is installed.
- **Make the rule a rule.** If a step must never be skipped, it belongs in a hook. Session 4 covers hooks.

One caution runs the other way: a skill can pre-approve tools for itself with an `allowed-tools` line. Read the top of a shared skill before you use it.

`SKILL.md` folders follow an open standard, [Agent Skills](https://agentskills.io). Codex, Cursor, Antigravity and Copilot read them too, each from its own folder. See the table in [request-to-rule.md](request-to-rule.md).

Source, checked November 2026: [Claude Code skills](https://code.claude.com/docs/en/skills).

## Other tools

The habits carry over, though the commands differ:

- Codex and Copilot also use `/compact`.
- Cursor uses `/summarize`.
- Antigravity compacts on its own.
- Most tools start fresh with `/clear` or `/new`.

See the table in [request-to-rule.md](request-to-rule.md).
