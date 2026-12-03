# From the browser to the app

If you've used Claude in a web browser, you already know most of the Claude desktop app. It's the same Claude, with the same sign-in: your chats, Projects, instructions, skills and connectors are all there. The app adds two things the browser can't do: it can work with files and folders on your computer, and it can show you how much Claude is holding.

## Get the app

Download it from [claude.com/download](https://claude.com/download), for Windows or Mac, and sign in with the account you use on the web.

## What carries over

| You set it up on the web | In the desktop app |
| --- | --- |
| Chats and Projects | The same chats and Projects, in the sidebar |
| Your instructions | The same, in **Settings**, under **Your Claude**, **Instructions** |
| Skills | The same, in **Customize**, **Skills** |
| Connectors | The same, in **Customize**, **Connectors** |
| Memory | The same, in **Settings**, under **Your Claude** |

Change something in one place and it changes everywhere you sign in. Anthropic is redesigning the app's layout, so a few of these names and places may differ in your version. Older layouts put instructions under **Settings**, **Account**, "Instructions for Claude."

## Three settings worth knowing

These live in **Settings**, on the web and in the app alike. Set them once, and they apply everywhere you sign in.

| Setting | Where | What it does | Good for |
| --- | --- | --- | --- |
| **Instructions** | **Settings**, **Your Claude** | Rules Claude reads at the start of every chat | Who you are, how you like answers, what to avoid: anything you'd otherwise repeat |
| **Memory** | **Settings**, **Your Claude** | Claude keeps what it learns about you from your chats, and uses it in later ones | Continuity between chats. You can see what it remembers, edit it, or switch "Generate memory from chats" off. |
| **Capabilities** | **Settings**, **Capabilities** | What Claude may do, such as run code and create files | Getting documents, spreadsheets and slides back as files. Skills need "Code execution and file creation" on. |

Memory is on by default for individual plans. On Team and Enterprise plans, the organization's owners decide.

## Your instructions: rules for every chat

You probably repeat some things in every chat: who you are, how you like answers, what to avoid. Write them once, in **Settings**, **Your Claude**, **Instructions**, and Claude reads them at the start of every chat.

Good instructions are short and specific:

- "I teach information systems at a university. Explain technical terms the first time you use them."
- "Keep answers under 200 words unless I ask for more."
- "Don't use em dashes."
- "End every answer with a one-line summary that starts 'In short:'."

A **Project's instructions** do the same for one Project: they apply to every chat in it, on top of yours.

Instructions are requests, not guarantees. Claude weighs them, and usually follows them.

## What the app adds

- **The Code tab.** Here Claude works in a folder you choose: it can read the files there, change them, and run programs, asking you first. You don't need to be a programmer to use it, and tomorrow's session runs a whole team of AI agents in it.
- **The context gauge.** A Code tab session shows how full Claude's working memory is, and what's filling it. [Context](5-context.md) explains it.
- **Connectors on your computer.** Besides the online connectors you know from the web, the app can run connectors on your own computer, called **desktop extensions**, which can reach things the web can't. [Connectors](4-connectors.md) covers both.

**Your files, two ways.** In Chat, Claude can't reach the files on your computer by itself: you upload them, or add a desktop extension that gives it the folders you choose. In the Code tab, working with the files in your folder is built in, with no connector needed. That's why the Code tab's gauge shows tools before you've added anything: some of them are the ones that read and write your files.

## One thing doesn't carry over

The Code tab doesn't read the instructions from your settings. Add a rule there and every chat follows it, but the Code tab's gauge doesn't move. The Code tab reads its own instructions, from a file in the project folder, called `CLAUDE.md`. That file is the second half of the session: see [Sharing your setup](6-sharing-your-setup.md) and [Break it up](7-break-it-up.md).

## Which plan you need

The desktop app works on every plan, including Free. Some features need a paid plan, and Anthropic changes the details often. A few, from Anthropic's help center in December 2026:

- **Projects:** every plan. Free allows five.
- **Skills:** every plan, with code execution turned on in **Settings**, **Capabilities**.
- **Custom connectors:** every plan. Free allows one.
- **Sharing a Project with teammates:** Team and Enterprise plans only.

---

Checked December 2026 against Anthropic's help center and the Claude desktop app for Windows.
