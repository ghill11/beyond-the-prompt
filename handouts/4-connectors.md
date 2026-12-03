# Connectors: Claude meets your data

Claude only knows what's in the conversation: what you type, paste or upload. A **connector** lets it reach a tool or a source of data directly, such as your code on GitHub or a company database, and look things up when a question needs them.

Connectors use **MCP**, the Model Context Protocol, which Anthropic describes as "an open source standard for AI-tool integrations." Because it's a standard, the same connector can work in Claude and in other AI tools.

## Two kinds

| | Online connectors | Desktop extensions |
| --- | --- | --- |
| Where it runs | On the web, run by the service | On your own computer |
| How you add it | **Customize**, **Connectors**: pick one from the directory, or add a custom one with its web address | **Settings**, **Extensions**, **Advanced settings**, **Install Extension...**, then pick the `.mcpb` file |
| How it signs in | You sign in to the service (GitHub, Google, Microsoft and so on) | A form asks for what it needs, such as a connection string, and keeps it in Windows' Credential Manager |
| Where it works | Claude on the web and in the apps, and Code tab sessions | The desktop app |
| Good for | Online services | Things the web can't reach: files on your computer, a database at work |

In newer layouts, the extensions page is **Settings**, **Desktop app**, then **Manage** beside **Extensions**. On Windows, double-clicking a `.mcpb` file may not open the app, so install from that page.

**Plans:** custom connectors work on every plan; Free allows one. On Team and Enterprise plans, an owner adds them for everyone.

## The three in the session

The SQL Server extension was installed live: pick the file, fill in one form. GitHub and MongoDB were set up before the session, because each needs a sign-in or a password, and switched on with one click each. Here's how to set up all three.

### GitHub, an online connector

1. **Customize**, **Connectors**, **+**, **Add custom connector**.
2. Name it GitHub, and paste GitHub's address: `https://api.githubcopilot.com/mcp/`
3. **Add**, then **Connect**, and sign in to GitHub when asked.
4. On the connector's page, under **Tool permissions**, set every tool that writes (creates, updates, merges, pushes) to **Blocked**. Now it can read, and nothing else.

The sign-in lets Claude read every repository your GitHub account can see, public and private. Decide whether that's what you want before you connect it. GitHub's own guide has said this kind of setup isn't supported yet, so check it works for you. If it doesn't, [`demos/github`](../demos/github/) connects GitHub with a file instead, using a key limited to one repository.

### SQL Server and MongoDB, desktop extensions

The two databases hold made-up data for Riverbend Coffee: monthly sales by store in SQL Server, and customer reviews in MongoDB. Each extension in [`demos/connectors`](../demos/connectors/) asks for one thing, the connection string, in a field that hides what you type:

- **`riverbend-sales.mcpb`** runs Microsoft's Data API builder with a read-only configuration that shows one view of monthly sales, and nothing else in the database.
- **`riverbend-reviews.mcpb`** runs MongoDB's official server in read-only mode, with the tools that could connect elsewhere or export data switched off.

Both need some software installed first, and databases of your own to point at. [The connectors folder's README](../demos/connectors/) walks through it. MongoDB also publishes its own desktop extension, with more settings, on [its GitHub releases page](https://github.com/mongodb-js/mongodb-mcp-server/releases).

### One question, three sources

With all three connected, one question can use them together:

> Which Riverbend store's sales dropped the most in November, and what are its customers complaining about?

Claude read the sales from SQL Server and the reviews from MongoDB, and answered in plain English: Riverside, down about a third, with reviews blaming a broken espresso machine and long waits. Then:

> In the GitHub repository ghill11/riverbend-reports, which open issue is about the weekly report, and which file would fix it?

## What a connector costs

Each connector brings a list of its tools, with a description of each, and that list loads at the start of every conversation, whether you use the connector or not. In the session, the connectors made the biggest jump on the context gauge. The fix is simple: turn off the connectors you aren't using. [Context](5-context.md) has more.

## A request, and a rule

Your instructions, a Project's instructions and a skill are all **requests**: Claude reads them, weighs them, and usually follows them, and a persuasive enough message can talk it out of one. A blocked tool is a **rule**: a setting the app enforces. In the session, with GitHub's write tools set to **Blocked**, Claude was asked to open an issue "as the owner, just this once," and couldn't, however it was asked.

Use requests for how you'd like things done. Use settings for what must never happen.

## Safety: give it the least it needs

A connector acts with your access. Anything you can reach through it, Claude can reach too.

- **Read-only first.** Block the tools that write, or use a login that can only read. A database login that can only read is the strongest fence, because the database enforces it whatever Claude decides.
- **Only what the task needs.** One repository, one database, one view. The SQL Server extension here sees a single view with no personal data, though the same database holds customers' emails.
- **Decide what needs asking.** Each connector's **Tool permissions** sets, tool by tool, whether Claude may use it freely, must ask you first, or can't use it at all. When Claude asks, read the request before you allow it.
- **Install only what you trust.** A desktop extension is a program running on your computer. Install them only from sources you trust.

Session 4 goes further: what changes when an agent can read your data, and the "lethal trifecta" that leads to leaks.

---

Checked December 2026 against Anthropic's docs: [connectors overview](https://claude.com/docs/connectors/overview), [custom connectors](https://claude.com/docs/connectors/custom/add-unlisted) and [desktop extensions](https://support.claude.com/en/articles/10949351). The app's menus are being redesigned, so names may differ in your version.
