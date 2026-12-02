# Skills: know-how Claude loads when it needs it

Some instructions matter only for one kind of task: how your team writes a customer notice, how a report is laid out, the checklist for a monthly close. Put them in your instructions and they take up room in every chat, even when you're asking about lunch. Paste them in each time and you'll forget a step.

A **skill** is a small package of instructions for one task. Claude keeps only its name and a one-line description in mind. When a task matches the description, it opens the skill and follows it.

## Turn one on

In the Claude desktop app (or on the web), open **Customize**, then **Skills**.

- **Anthropic's skills** create and edit Word documents, Excel spreadsheets, PowerPoint decks and PDFs. Turn one on with its switch.
- **Your own:** choose **+**, **Create skill**, **Upload a skill**, and pick a ZIP file (below).

Skills need code execution, so check that it's on in **Settings**, **Capabilities** ("Code execution and file creation," or "Create and edit files" in newer layouts). On Team and Enterprise plans, an owner may need to allow skills first.

## The skill from the session

[`demos/skills/riverbend-announcement`](../demos/skills/riverbend-announcement/) writes customer announcements for Riverbend Coffee, a fictional coffee chain, in a fixed house style. Download [`riverbend-announcement.zip`](../demos/skills/riverbend-announcement.zip), upload it, and ask:

> Write a short announcement that the Riverside store's espresso machine is fixed and espresso drinks are back.

You'll see Claude use the skill, and the announcement will end with the house sign-off: "See you at the counter. The Riverbend crew." Ask the same thing with the skill turned off, and you get a generic announcement.

## What's inside

A skill is a folder with one text file in it, `SKILL.md`. The top of the file is the part Claude always sees:

```markdown
---
name: riverbend-announcement
description: Writes Riverbend Coffee customer announcements in the house style. Use when asked to write or draft an announcement, notice or update for Riverbend customers.
---
```

Below that come the instructions, in plain words: the shape of an announcement, the voice, the sign-off. A skill can also hold other files, such as a template or a script, which Claude opens only when the instructions point to them.

To upload a skill, put its folder in a ZIP file. On Windows 11, right-click the folder and choose **Compress to**, **ZIP File** (on Windows 10, **Send to**, **Compressed (zipped) folder**). On a Mac, right-click it and choose **Compress**. The folder's name must match the skill's `name`.

## It loads in three steps

1. **Always:** only the name and description. That's why a skill barely moves the context gauge.
2. **When a task matches:** the rest of `SKILL.md`.
3. **When the instructions point to them:** any other files in the folder.

This is **progressive disclosure**: Claude holds a short index and brings in the rest when it's needed. [Break it up](6-break-it-up.md) uses the same idea for instruction files.

## Write the description like a trigger

Claude decides whether to use a skill from its description alone, so the description has to say what the skill does and when to use it. A good pattern: one sentence on what it does, then "Use when..."

- Weak: "Announcement helper."
- Better: "Writes Riverbend Coffee customer announcements in the house style. Use when asked to write or draft an announcement, notice or update for Riverbend customers."

The name can be up to 64 characters and the description up to 200.

## From a prompt you keep pasting to a skill

If you paste the same long prompt again and again, that's a skill waiting to happen. The easiest way to make one is to ask Claude: "Turn this prompt into a skill, as a ZIP I can upload, with a name and a description that says when to use it." Read what it wrote, then upload it.

## Skills go further than chat

- **In the Code tab,** your skills come along: a Code tab session loads the skills you've turned on.
- **In a project folder,** a skill can live in `.claude/skills/`, so everyone who uses the folder gets it. [Sharing your setup](5-sharing-your-setup.md) covers that.
- **In other tools:** skills are an open standard, and OpenAI's Codex, Cursor, GitHub Copilot and others read the same `SKILL.md` folders.

A skill is still a request: Claude can skip a step. For steps that must always happen, session 4 shows rules the tool enforces.

---

Checked December 2026 against Anthropic's help center: [Use skills in Claude](https://support.claude.com/en/articles/12512180) and [How to create custom skills](https://support.claude.com/en/articles/12512198).
