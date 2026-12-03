# Break it up: load each part when it's needed

An instruction file loads into every session, all of it, whatever the task. As a project grows, so does the file, and every line costs room in the window every time. The fix has a name from interface design, **progressive disclosure**: show only what's needed now, and bring in the rest when it's needed.

## What the session measured

The same Riverbend project, in a new Code tab session each time, before typing anything:

| Folder | Instructions | Tokens at the start |
| --- | --- | --- |
| `1-start` | None | The baseline |
| `2-one-file` | One `CLAUDE.md`, 230 lines | About 4,300 more (Claude Code 2.1.312) |
| `3-split` | A 21-line `CLAUDE.md`, two rule files and a skill | About 600 more: roughly 86% less, with nothing lost |

The folders are in [`demos/riverbend`](../demos/riverbend/), with a table of where each part of the big file went.

## Five ways to load less

| When it loads | How | Use it for |
| --- | --- | --- |
| Every session | A short `CLAUDE.md`: an index | What the project is, the few rules for every task, and where to find the rest |
| When Claude works on matching files | A rule file in `.claude/rules/`, with a `paths:` list at the top | Conventions for one kind of file, such as SQL or Python |
| When a task calls for it | A skill: its name and description wait in the window; the steps load when they're used | Procedures you need sometimes, such as releasing or writing an announcement |
| When Claude decides to look | A plain-words pointer: "Before changing the report, read `docs/report-format.md`." | Reference material. Say *when* to read it, because Claude decides whether to open it. |
| Never, in this window | A helper agent reads in its own window and hands back a summary | Wide searches. Session 4 builds a team of these. |

A rule file is ordinary text with a short header that says which files it applies to:

```markdown
---
paths:
  - "sql/**/*.sql"
---

# SQL conventions

- Keywords in UPPER CASE, identifiers in lower_snake_case.
```

## Three things that go wrong in a big file

- **Drift.** The demo's big file said Python 3.9; the README said 3.11. Two copies of a fact drift apart, and Claude can't tell which is right. Keep one copy, and point to it.
- **Shouting.** Its last section repeated six rules in capitals. A rule that has to be shouted isn't working; session 4 shows how to make it a rule the tool enforces.
- **Imports don't shrink anything.** `@README.md` in a `CLAUDE.md` pulls the README in without copying it, which stops drift. But the imported file still loads at the start. Anthropic's guidance is to keep each `CLAUDE.md` under 200 lines.

## Who else does this

Rules that load only for some files existed in several tools before skills did. Skills, the form you saw today, started with Anthropic's **Agent Skills**, and they're now an open standard that other tools use too:

- **October 16, 2025:** Anthropic launched Agent Skills. ([Anthropic](https://claude.com/blog/skills))
- **December 18, 2025:** Anthropic published the format as an open standard, at [agentskills.io](https://agentskills.io). GitHub Copilot added support the same day. ([GitHub](https://github.blog/changelog/2025-12-18-github-copilot-now-supports-agent-skills/))
- **Since then:** OpenAI's Codex says its skills "build on the open agent skills standard" ([OpenAI](https://learn.chatgpt.com/docs/build-skills)), Cursor added skills in version 2.4 in January 2026 ([Cursor](https://cursor.com/changelog/2-4)), and Gemini CLI and Google's Antigravity read the same `SKILL.md` folders.
- **October 22, 2026:** Anthropic donated Agent Skills to the Agentic AI Foundation, part of the Linux Foundation. Anthropic counts over 70 platforms using it. ([Anthropic](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation))

So Anthropic introduced skills, and the field adopted them. The practical upshot: a skill you write once works in several tools.

Each tool also has its own way to load rules only for some files. The file names differ:

| | Claude Code | OpenAI Codex | Cursor | Google Antigravity | GitHub Copilot |
| --- | --- | --- | --- | --- | --- |
| Project instructions | `CLAUDE.md` | `AGENTS.md` | `.cursor/rules/*.mdc`, `AGENTS.md` | `AGENTS.md`, `GEMINI.md` | `.github/copilot-instructions.md`, `AGENTS.md` |
| Rules for some files only | `.claude/rules/*.md` with `paths:` | A nested `AGENTS.md` in that folder | `.mdc` rules with `globs:` | `.agents/rules/*.md` with `globs:` | `.github/instructions/*.instructions.md` with `applyTo:` |
| Skills | `.claude/skills/` | `.agents/skills/` | `.cursor/skills/`, `.agents/skills/` | `.agents/skills/` | `.github/skills/`, `.agents/skills/` |

Sources for the table, checked November 2026: [Claude Code](https://code.claude.com/docs/en/memory), [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [Cursor](https://cursor.com/docs/context/rules), [Antigravity](https://antigravity.google/docs/rules), [Copilot](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions).

## Let Claude do the splitting

You don't have to split a file by hand. Open a session in the project and ask: "Read CLAUDE.md. Suggest how to split it so that only what every task needs loads at the start: which parts become rule files, which become skills, and which can be deleted because you can read them from the code." Then review what it proposes before you accept it.

---

Checked December 2026. These tools change monthly, so check each one's docs for your version.
