# Beyond the Prompt: Quick Reference

Prompting is what you say. Context is everything the model sees. This page is the short version of session 3; the other handouts carry the detail.

## Chat or agent

A chat answers. An agent acts: it reads your files, runs commands and uses tools. So what it sees matters more, and what it's allowed to do matters at all.

## Context is a budget

Before you type a word, the window already holds the system prompt, every tool's definition, your instruction files, every skill's description, and saved memory. Then every message, file read and command output adds to it. Models use a crowded window less well.

| Habit | How | When |
| --- | --- | --- |
| Check the budget | The desktop app's context view, or `/context` | At the start, and when answers slip |
| Start clean | `/clear` | Between unrelated tasks |
| Summarize on purpose | `/compact` | At a milestone |
| Back out of a dead end | `/rewind`, or Esc twice | When an approach failed |

## Where instruction files live

| File | Applies to |
| --- | --- |
| `~/.claude/CLAUDE.md` | You, in every project |
| `CLAUDE.md` in the project | Everyone on the project (commit it) |
| `CLAUDE.local.md` | You, in this project (don't commit it) |
| `AGENTS.md` | Codex and many other tools |

Keep each under 200 lines. An `@path` import gives one source of truth, but the imported file still loads at launch.

## Load it when it's needed

| When it loads | How |
| --- | --- |
| Every session | The root `CLAUDE.md`: a short index |
| When matching files are touched | `.claude/rules/*.md` with `paths:` |
| When the task calls for it | Skills |
| When the agent decides to look | A pointer that says when to read the file |
| Never, in this window | Subagents return only a summary |

The demo project went from 4,300 tokens at launch to about 600, with nothing lost.

## Skills

A skill is a folder with a `SKILL.md`: a name and description at the top, the steps below, files beside it. The description is always loaded (about 50 tokens), the steps load when the task matches or you call `/name`, and bundled files load only when the steps point to them. Write the description like a trigger: what it does, then "Use when..."

## MCP, safely

The Model Context Protocol plugs tools and data into an agent; the same server works across tools. A server acts with your access, so give it the least it needs:

| Layer | How | Enforced by |
| --- | --- | --- |
| Read-only access | A login or token that can only read | The database or service |
| Keys outside files | `${NAME}` in `.mcp.json`, the value in an environment variable | Your computer |
| Views, not tables | Expose a view: only the columns and rows you choose | The database, and the server's config |
| Fewer tools | Switch off the tools the task doesn't need | The server's config |

Share `.mcp.json` with the team: it holds names, not secrets.

## Request or rule?

Everything you write down for an agent (a prompt, instruction files, skills) is a request: the model weighs it. Settings the tool enforces, such as permissions and hooks, are rules. One line turns a "never" into a rule:

```json
{ "permissions": { "deny": ["Edit(/data/sales.csv)"] } }
```

It holds even when someone talks the model out of the instruction. More in "From request to rule," and in session 4.

## Three things to try

1. Find your biggest row in the context view.
2. Move one section of your instruction file, or a prompt you keep pasting, into a rule or a skill.
3. Connect one tool: add one MCP server to a project, with a key that can read only what the task needs.
