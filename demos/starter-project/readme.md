# Starter project

A small example of how a project folder is set up for Claude.

| File | What it does |
|---|---|
| `CLAUDE.md` | Instructions Claude reads at the start of every session in this folder. |
| `readme.md` | This file. `CLAUDE.md` pulls it in with `@readme.md`, so Claude reads it every session too. |
| `style-guide.md` | Named in `CLAUDE.md` without an `@`. Claude opens it only when a task calls for it. |
| `.claude/skills/eli5/SKILL.md` | A skill. Say "ELI5..." or "explain this to my manager" and Claude follows it. It's [ELI5](https://github.com/DreambigOu/ELI5), shared on GitHub under the MIT license. |

## Try it

- "What is this project?" Claude already knows: this file was loaded at the start.
- "Write a two-line note telling students about Friday's quiz." Claude reads `style-guide.md` first.
- "ELI5 what CLAUDE.md does." Claude uses the ELI5 skill.
