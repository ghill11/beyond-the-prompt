# Context: what Claude is holding

The **context window** is Claude's working memory: everything it can see at once. Your messages, its answers, every file it reads, every tool it can use, and the instructions it starts with all sit in that one window. With every message you send, Claude reads the whole window again.

Today's session added one thing at a time and checked the window after each. This handout explains what you saw.

## Where to see it

In the Claude desktop app, open the **Code** tab, start a session and send a first message, even just "hi": the numbers appear once Claude answers. The session's details panel has a **Context** card: its header shows how full the window is, as a percentage, and opening it shows the usage by category. Typing `/context` in the message box prints the same breakdown.

The Chat tab doesn't show this, but the same idea applies there: everything in the conversation, plus your instructions and connectors, takes up room.

Anthropic is redesigning the app's layout, so the card may move. Check where it is in your version.

## What's in it before you type

A new session isn't empty. Before your first message, the window already holds:

- Claude's own instructions (the system prompt) and its built-in tools
- The **name and description** of every skill you've turned on
- The **names** of your connectors' tools. Their descriptions wait until Claude needs one.
- Your **instruction files** (`CLAUDE.md`), in the Code tab
- Memory that Claude saved for itself

Then everything adds up: each message, each answer, each file read and each tool's result.

## What each addition cost in the session

| What we added | Where it was added | What it put in the window |
| --- | --- | --- |
| Nothing | | Claude's own instructions and tools |
| Your instructions | Settings, **Instructions** | Nothing in the Code tab. Chat instructions apply to chats; the Code tab reads its own, from a file. |
| A skill | **Customize**, **Skills** | Only its name and description, until a task needs it |
| Connectors | **Settings**, **Desktop app**, **Extensions** | Very little at first. Tool descriptions wait until Claude needs them: the row **MCP tools (deferred)**. |
| An instruction file | `CLAUDE.md` in the project folder | Every line of it, in every session: the biggest jump, about 4,300 tokens |
| The same file, broken up | A short `CLAUDE.md`, rules and a skill | Only the short index, about 550 tokens, until the rest is needed |

Your numbers depend on the app's version and on what you've connected. Measure your own.

## Why a full window works worse

More room doesn't mean better answers.

- **Context rot.** In 2025, Chroma tested 18 models and found their performance "grows increasingly unreliable as input length grows," even on simple tasks. Irrelevant material that resembles the answer made it worse. ([Chroma, "Context Rot," July 2025](https://www.trychroma.com/research/context-rot))
- **An attention budget.** Anthropic describes context as "a finite resource with diminishing marginal returns": every extra piece of text competes for the model's attention. ([Anthropic, "Effective context engineering for AI agents," September 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents))
- **Cost.** Every message sends the whole conversation again, so a long conversation uses up your plan's limits faster.

## The 40% line

A common rule of thumb among people who use AI agents daily is to start fresh at about 40% full, well before the window runs out. Claude Code now builds a version of that in. Its **auto** setting summarizes the conversation (it **compacts**) at 400,000 tokens on models with a 1 million token window: 40% of the window. Anthropic's reason is cost: "Your later requests are smaller when compaction runs sooner, so long sessions use fewer tokens." ([Claude Code docs, model configuration](https://code.claude.com/docs/en/model-config))

Compacting replaces older messages with a summary, and a summary always leaves details out. So don't wait for it. Start fresh when a task is done.

To see or change the setting, type `/autocompact` in a Code tab session. `auto` is the default; `1M` turns the early compacting off.

## Habits that keep the window lean

| Habit | How |
| --- | --- |
| One task per conversation | Start a new chat or session when the task changes. A fresh window beats a crowded one. |
| Check the gauge | Glance at the Context card at the start, and again when answers start to slip. |
| Turn off what you don't use | Skills' descriptions and connectors' tool names load every time, and each connector is one more thing Claude can reach. |
| Summarize on purpose | At a milestone, type `/compact`, and say what to keep: `/compact keep the decisions and the open questions`. |
| Keep instruction files short | Every line loads every time. [Break it up](7-break-it-up.md) shows how. |

---

Checked against the Claude desktop app and Claude Code 2.1.334, December 2026. The app's menus are being redesigned, so names and places may differ in your version.
