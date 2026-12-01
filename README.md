# Beyond the Prompt

Materials for **Beyond the Prompt: Context, Instructions, and Tools**, a one-hour webinar on Tuesday, December 8, 2026. It's session 3 of Tech Talks @ ArCA, a four-part series hosted by Arkansas Coding Academy and the University of Central Arkansas College of Business, Department of Computer Information Systems & Analytics.

Prompting is what you say. Context is everything the model sees. This repo covers the second part:

- what fills an agent's context window
- how to write instructions it reads every session
- how to load details only when they're needed, including skills
- how to connect the agent to your tools and data with MCP, and keep that safe: read-only access, keys outside your files, and views instead of tables

For self-study, it also covers which settings an agent can't talk its way around, which the hour had no room for: see [From request to rule](handouts/request-to-rule.md) and the [Deny a secret](demos/deny-a-secret/) demo.

The examples use Claude Code, run in its desktop app. The ideas apply to any agentic tool, and the handouts map them to Codex, Cursor, Antigravity and Copilot.

## Handouts

| Handout | What's in it |
| --- | --- |
| [Quick reference](handouts/quick-reference.md) | The whole session on one page. Also [as a PDF](https://ghill11.github.io/beyond-the-prompt/files/quick-reference.pdf) to print. |
| [Context habits](handouts/context-habits.md) | What fills the context window, why it matters, habits that keep it clean, `@` imports, progressive disclosure, and writing a skill |
| [From request to rule](handouts/request-to-rule.md) | Every place you can put an instruction for an agent, how long each one lasts, and which ones are enforced. Includes the equivalents in other tools. |
| [MCP basics](handouts/mcp-basics.md) | What MCP is, where each tool keeps its config, keeping keys out of files, least privilege, trust, and four examples, two of them shown live |
| [Techniques](handouts/techniques.md) | The habits the session had no time for: plan mode, effort, rewind, parallel sessions, worktrees, remote control and more, in the desktop app and the terminal |

## Demos

| Demo | What it shows |
| --- | --- |
| [Splitting an overgrown CLAUDE.md](demos/claude-md-split/) | The same project before and after progressive disclosure, with a skill. Measured in Claude Code: over 80% less loaded at launch, with nothing lost. |
| [Deny a secret](demos/deny-a-secret/) | For self-study: a fake `.env` file, and the one setting that keeps an agent from reading it, however it's asked |
| [GitHub through MCP](demos/mcp-github/) | An agent that reads GitHub issues and local code together, and how to set it up on a repository of your own |
| [Two databases through MCP](demos/mcp-databases/) | One question answered from SQL Server and MongoDB, behind three layers: read-only logins, keys in environment variables, and a view instead of the tables. Made-up data and setup scripts included. |

## What you need

- [Claude Code](https://code.claude.com/docs), in the desktop app or the terminal, to run the demos. You don't need it to read the handouts.
- Python 3.11 or later, only if you want to run the sample project's code.

The first time you open a demo folder in Claude Code, it asks whether you trust the folder. Read the folder's `.claude/` settings first, then say yes.

To get everything at once, use **Code, Download ZIP** on GitHub, or the download button on [the session's site](https://ghill11.github.io/beyond-the-prompt/).

## Next session

Session 4, **From Agent to Team: Workflows, Harnesses, and Guardrails** (Wednesday, December 9, 2026), builds a small team of AI agents and the rules that keep it in line. It has [its own repo](https://github.com/ghill11/from-agent-to-team), and you don't need this one to follow it.
