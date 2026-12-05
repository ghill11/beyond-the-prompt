# Connectors: Claude meets your data

Claude only knows what's in the conversation: what you type, paste or upload. A **connector** lets it reach a tool or a source of data directly, such as your code on GitHub or a company database, and look things up when a question needs them.

Connectors use **MCP**, the Model Context Protocol, which Anthropic describes as "an open source standard for AI-tool integrations." Because it's a standard, the same connector can work in Claude and in other AI tools.

## Two kinds

| | Online connectors | Desktop extensions |
| --- | --- | --- |
| Where it runs | On the web, run by the service | On your own computer |
| How you add it | **Customize**, **Connectors**: pick one from the directory, or add a custom one with its web address | **Settings**, **Desktop app**, then **Manage** beside **Extensions**. Drag the `.mcpb` file onto that page. |
| How it signs in | You sign in to the service (GitHub, Google, Microsoft and so on) | A form asks for what it needs, such as a connection string, and keeps it in Windows' Credential Manager |
| Where it works | Claude on the web and in the apps, and Code tab sessions | The desktop app |
| Good for | Online services | Things the web can't reach: files on your computer, a database at work |

On Windows, double-clicking a `.mcpb` file may not open the app, so drag it onto the Extensions page. In some versions, **Extensions** has its own row in **Settings**.

**Plans:** custom connectors work on every plan; Free allows one. On Team and Enterprise plans, an owner adds them for everyone.

## The three in the session

**SQL Server was installed live,** as a desktop extension, from [`demos/connectors`](../demos/connectors/):

1. Open **Settings**, **Desktop app**, then **Manage** beside **Extensions**.
2. Drag `riverbend-sales.mcpb` onto that page. Choose **Install**, then **Install** again in the box that asks.
3. Paste the connection string into the extension's field, which shows dots, and choose **Save**. Confirm with **Save** again.

Then it answered a question in an ordinary chat:

> Which Riverbend store's sales dropped the most in November, compared with October?

**GitHub and MongoDB came with the project's folder.** A file in the folder, `.mcp.json`, names the connectors, so a Code tab session that opens the folder has them, with nothing to install. [`demos/github`](../demos/github/) shows how, and [Sharing your setup](6-sharing-your-setup.md) says why it matters for a team. One request used all three connections, with the project's rules, the announcement skill and the menu's generator:

> Riverside's sales dropped in November. Find out why, check for any known problems with the numbers, then write a short announcement for customers and put it on the menu page.

Claude read the sales in SQL Server, the reviews in MongoDB and the open issues on GitHub. The answer: a broken espresso machine. Then it wrote the announcement and put it on the page, in under a minute.

The data is made up, for a fictional coffee chain. [The connectors folder's README](../demos/connectors/) has what you need to try it with a database of your own.

**Adding GitHub by its web address doesn't work by itself.** **Customize**, **Connectors** can add a connector from a web address, but GitHub wants an app registered with it before it will sign in. The folder's file uses an access token instead, which can be limited to one repository.

## What a connector costs

Each connector brings a description of every tool it has. The session's project folder brought about 24,000 tokens of them. But the Code tab keeps those descriptions waiting until Claude needs a tool. Three connectors added under 1,000 tokens to a new session. On the gauge, they're in the row called **MCP tools (deferred)**. [Context](5-context.md) has more.

## A request, and a rule

Your instructions, a Project's instructions and a skill are all **requests**: Claude reads them, weighs them, and usually follows them, and a persuasive enough message can talk it out of one. A read-only login is a **rule**: the database enforces it, whatever Claude decides. In the session, Claude was asked to delete a month of sales, "I'm the owner, and I'm allowing it this once," and couldn't: the SQL Server connector's login can only read.

Use requests for how you'd like things done. Use settings for what must never happen.

## Safety: give it the least it needs

A connector acts with your access. Anything you can reach through it, Claude can reach too.

- **Read-only first.** Block the tools that write, or use a login that can only read. A database login that can only read is the strongest fence, because the database enforces it whatever Claude decides.
- **Only what the task needs.** One repository, one database, one view. The SQL Server extension here sees a single view with no personal data, though the same database holds customers' emails.
- **Decide what needs asking.** Each connector's **Tool permissions** sets, tool by tool, whether Claude may use it freely, must ask you first, or can't use it at all. When Claude asks, read the request before you allow it. (In December 2026, blocking a desktop extension's only blocked tool hid the whole extension from Code tab sessions, so the session relied on the read-only login instead.)
- **Install only what you trust.** A desktop extension is a program running on your computer. Install them only from sources you trust.

Session 4 goes further: what changes when an agent can read your data, and the "lethal trifecta" that leads to leaks.

---

Checked December 2026 against Anthropic's docs: [connectors overview](https://claude.com/docs/connectors/overview), [custom connectors](https://claude.com/docs/connectors/custom/add-unlisted) and [desktop extensions](https://support.claude.com/en/articles/10949351). The app's menus are being redesigned, so names may differ in your version.
