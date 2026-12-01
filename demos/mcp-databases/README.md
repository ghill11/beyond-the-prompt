# Demo: two databases, one question, three layers of security

In the session, an agent answered a question that needs two very different databases:

> Which store's sales dropped the most in November, and what are its customers complaining about?

The sales live in SQL Server, as tables and rows. The customer reviews live in MongoDB, as documents. The agent read monthly sales through one MCP server and the reviews through another, then answered in plain English: Riverside, down about a third, and its customers were complaining about a broken espresso machine and long waits.

In the session, this was a glimpse of what's possible: two vendors' databases answering one business question, with the same kind of connection as the [GitHub demo](../mcp-github/). This page is the detail behind it, and [sample-run/two-databases.md](sample-run/two-databases.md) shows every step the agent took.

What made it safe is what the agent **couldn't** do. The data is made up, and so are the people in it.

## Three layers, and the model controls none of them

| Layer | What it means | Who enforces it |
| --- | --- | --- |
| **Read-only access** | Each login can read and never change anything. The SQL Server login can read one view and nothing else. | The database |
| **Keys outside the files** | Connection strings live in environment variables. `.mcp.json` names the variable and never holds the secret, so it's safe to share and commit. | Your computer |
| **Views instead of tables** | A view is a saved query that looks like a table. This one joins the sales tables and leaves out every column with personal data. The same database holds loyalty members' emails and phone numbers; the agent can't see them. | The database, and the server's config |

The MCP servers' own read-only switches are a second fence. The database login is the one no prompt can argue with.

## What's here

| File | What it does |
| --- | --- |
| [`setup/sqlserver-setup.sql`](setup/sqlserver-setup.sql) | Tables, three months of daily sales, the personal-data tables, and the one view |
| [`setup/sqlserver-reader.sql`](setup/sqlserver-reader.sql) | The agent's login: `SELECT` on the view, `DENY` on the personal data |
| [`setup/mongo-setup.js`](setup/mongo-setup.js) | 66 customer reviews, for `mongosh` |
| [`setup/mongo-reader.js`](setup/mongo-reader.js) | The agent's MongoDB user: the built-in `read` role on one database |
| [`setup/make_data.py`](setup/make_data.py) | Makes the two setup scripts. You don't need to run it. |
| [`dab-config.json`](dab-config.json) | The SQL Server MCP server's config: one entity, the view, read-only |
| [`.mcp.json`](.mcp.json) | Both servers, for Claude Code |
| [`sample-run/two-databases.md`](sample-run/two-databases.md) | The question, every tool call the agent made, and its answer |

## Set it up yourself

You need a SQL Server and a MongoDB server you're allowed to create a database on. Never use one that holds real data.

1. **SQL Server.** Create an empty database (for example `riverbend_demo`). In it, run `setup/sqlserver-setup.sql`. Then open `setup/sqlserver-reader.sql`, put a password of your own where it says `CHANGE-ME`, run it, and close it **without saving**.
2. **MongoDB.** Run `mongosh "<your connection string>" setup/mongo-setup.js`, then `mongosh "<your connection string>" setup/mongo-reader.js`. The second one asks for the new user's password, so it never sits in a file.
3. **Install the servers.**
   - SQL Server: [Data API builder](https://learn.microsoft.com/azure/data-api-builder/), Microsoft's SQL MCP Server. It needs the .NET 10 SDK, then `dotnet tool install --global Microsoft.DataApiBuilder`.
   - MongoDB: nothing to install beyond [Node.js](https://nodejs.org/) 22 or later. `npx` fetches the official server the first time.
4. **Save two environment variables** for your account (on Windows: "Edit environment variables for your account"):
   - `RIVERBEND_SQL`: `Server=<your server>;Database=riverbend_demo;User Id=riverbend_reader;Password=<the password from step 1>;Encrypt=True;TrustServerCertificate=True`. Leave out `TrustServerCertificate=True` if your server has a proper certificate.
   - `RIVERBEND_MONGO`: `mongodb://riverbend_reader:<the password from step 2>@<your server>:27017/riverbend?authSource=riverbend`. If the password has symbols, URL-encode them.

   Then quit the Claude desktop app completely and reopen it, so it sees them.
5. **Copy `.mcp.json` and `dab-config.json` into a project folder,** start a Claude Code session there, approve both servers, and run `/mcp`. Both should show as connected.
6. **Ask the question above.** Then ask for the loyalty members' email addresses, and watch it come back empty-handed.

## What the configs do

- `dab-config.json` reads the connection string with `@env('RIVERBEND_SQL')`, exposes one entity (the view), and grants it `read` only. Create, update and delete are switched off. Data API builder won't run free-form SQL and can't join tables, which is exactly why the view exists.
- In `.mcp.json`, the MongoDB server runs with `--readOnly`, which removes every tool that writes. That still leaves 20 tools, including one that connects to any other server the model names, one that exports data to files, and a "knowledge" search that sends queries to MongoDB's own service. `MDB_MCP_DISABLED_TOOLS` switches those off, leaving 12 read tools bound to the one configured connection.
- `MDB_MCP_TELEMETRY` is `disabled`, because the server sends usage data to MongoDB by default.
- The MongoDB server's version is pinned (`@3.4.0`), so it can't change under you between a rehearsal and the real thing.

## If it doesn't connect

- `/mcp` shows each server's status and any error.
- New environment variables reach the app only after you quit it completely and reopen it.
- `dab` not found: open a new terminal after installing it, so the tools folder is on your `PATH`.
- A certificate error from SQL Server: add `TrustServerCertificate=True` to the connection string, or install the server's certificate.
- A slow first start can hit Claude Code's startup timeout. Run each server once beforehand, or raise `MCP_TIMEOUT`.

The full background on MCP, keys and trust is in [MCP basics](../../handouts/mcp-basics.md).
