# Beyond the Prompt: Quick Reference

Everything you learned in the browser works in the Claude desktop app. The app adds your computer, and a gauge that shows what Claude is holding.

## Where things are in the app

| What | Where |
| --- | --- |
| Instructions for every chat | **Settings**, **Your Claude**, **Instructions** |
| Memory between chats | **Settings**, **Your Claude**, **Memory** |
| Letting Claude create files | **Settings**, **Capabilities** |
| Skills | **Customize**, **Skills** |
| Online connectors | **Customize**, **Connectors** |
| Connectors on your computer | **Settings**, **Desktop app**, **Extensions**: drag the file in |
| The gauge | **Code** tab: say hi, then open the **Context** card |

Anthropic is redesigning the app, so a few names may differ in your version.

## What each addition costs

| You add | It loads |
| --- | --- |
| Instructions | Into every chat. Not into the Code tab. |
| A skill | Its name and description; the rest when needed |
| A connector | Its tools' names; descriptions when needed |
| `CLAUDE.md` | Every line, every Code tab session |
| A split `CLAUDE.md` | A short index; the rest when needed |

## Make it repeatable

Like a result? Ask Claude for a generator: a small program that makes it, the same way every time. Then change the program, not the result, and check the diff: one change asked for, one change made.

## Skills

A folder with a `SKILL.md`: a name, a description that says what it does and when to use it ("Use when..."), then the steps. Upload the `SKILL.md` file, or its folder as a ZIP. Skills are an open standard: other AI tools read them too.

## Connectors, safely

Connectors use MCP, an open standard. Give each one the least it needs: block the tools that write, use logins that can only read, and connect one repository or one view, not everything. Turn off the ones you aren't using.

**A request or a rule?** Instructions and skills are requests: Claude weighs them. A read-only login is a rule: Claude can't change anything, however it's asked.

## A full window works worse

Answers grow less reliable as the window fills (context rot), and long chats cost more. Claude Code's auto setting summarizes at 400K tokens on a 1M window: 40%. One task per conversation; start fresh when it's done.

## Sharing your setup

| | A shared Project | A folder on GitHub |
| --- | --- | --- |
| Plans | Team and Enterprise | Any |
| History of changes | No | Every change, who and when |
| Setup lives in | Your organization's account | `CLAUDE.md`, `.claude/skills`, `.mcp.json` |

## Three things to try

1. Open the Code tab and read your own gauge.
2. Turn a prompt you keep pasting into a skill.
3. Find what your connectors bring: the gauge's **MCP tools (deferred)** row.
