# Demo: two databases, connected by clicking

Two desktop extensions for the Claude desktop app, each a `.mcpb` file you install from the app's settings. They connect Claude to two databases of made-up data for Riverbend Coffee, a fictional coffee chain:

| File | Connects to | What Claude can see |
| --- | --- | --- |
| [`riverbend-sales.mcpb`](riverbend-sales.mcpb) | SQL Server | One view: units and revenue by store, product and month, September to November 2026. It also offers one tool that deletes, so there's something to block; the database refuses deletes either way. |
| [`riverbend-reviews.mcpb`](riverbend-reviews.mcpb) | MongoDB | 66 customer reviews. Read-only, with the tools that connect elsewhere, export data or send searches to MongoDB's own service switched off. |

In the session, SQL Server was installed live, and MongoDB came with a project's folder ([Connectors](../../handouts/4-connectors.md) explains both). With both extensions installed, one question can use them together:

> Which Riverbend store's sales dropped the most in November, and what are its customers complaining about?

The answer: Riverside, down about a third, and its reviews blame a broken espresso machine and long waits. [`databases/sample-run/two-databases.md`](databases/sample-run/two-databases.md) shows every step of a recorded run.

## Why this is safe to show

What makes it safe is what Claude **can't** do, and none of it depends on the model behaving:

| Layer | What it means | Who enforces it |
| --- | --- | --- |
| Read-only logins | Each login can read and never change anything. The SQL Server login can read one view and nothing else. | The database |
| A view, not the tables | The view joins the sales tables and leaves out every column with personal data. The same database holds loyalty members' emails and phone numbers; Claude can't see them. | The database |
| Keys kept secret | The connection strings go into the extensions' forms, which store them in Windows' Credential Manager, never in a file. | Your computer |
| Read-only servers | The SQL Server configuration allows only reading, and MongoDB's server runs in its read-only mode. | The extension |

## Install them

You need your own SQL Server and MongoDB servers to point at, set up as below. Never use a server that holds real data. Install only the ones you want.

1. **Install the software each one needs:**
   - For SQL Server: the [.NET SDK](https://dotnet.microsoft.com/download), then Microsoft's Data API builder, from a terminal: `dotnet tool install --global Microsoft.DataApiBuilder`
   - For MongoDB: [Node.js](https://nodejs.org/), version 22 or later
2. **Open the Extensions page.** In the Claude desktop app: **Settings**, **Desktop app**, then **Manage** beside **Extensions**.
3. **Drag each `.mcpb` file onto that page.** Choose **Install**, then **Install** again in the box that asks. Paste its key (below) into the field, and choose **Save**, then **Save** again. If its switch is off, turn it on. On Windows, double-clicking the file may not open the app.
4. **Ask the question above** in a new chat.

To change a connection string later, or to turn an extension off, open the same **Extensions** page.

## Set up the databases

1. **SQL Server.** Create an empty database, such as `riverbend_demo`. In it, run [`databases/setup/sqlserver-setup.sql`](databases/setup/sqlserver-setup.sql): the tables, three months of daily sales, the personal-data tables, and the one view. Then open [`databases/setup/sqlserver-reader.sql`](databases/setup/sqlserver-reader.sql), put a password of your own where it says `CHANGE-ME`, run it, and close it **without saving**. It creates the login that can read the view and nothing else.
2. **MongoDB.** Run [`databases/setup/mongo-setup.js`](databases/setup/mongo-setup.js) and then [`databases/setup/mongo-reader.js`](databases/setup/mongo-reader.js) with `mongosh "<your connection string>" <file>`. The second asks for the new reader's password, so it never sits in a file.
3. **Your connection strings** look like these:
   - SQL Server: `Server=<your server>;Database=riverbend_demo;User Id=riverbend_reader;Password=<password>;Encrypt=True;TrustServerCertificate=True`. Leave out `TrustServerCertificate=True` if your server has a proper certificate.
   - MongoDB: `mongodb://riverbend_reader:<password>@<your server>:27017/riverbend?authSource=riverbend`. If the password has symbols, URL-encode them.

## What's inside

A `.mcpb` file is a ZIP with a `manifest.json` that tells Claude what to run and what to ask for. The source folders sit beside the files:

- [`riverbend-sales/`](riverbend-sales/): the manifest, a small launcher, and [`dab-config.json`](riverbend-sales/dab-config.json), which exposes one entity (the view) with `read` permission only. Data API builder won't run free-form SQL and can't join tables, which is why the view exists.
- [`riverbend-reviews/`](riverbend-reviews/): the manifest and a launcher that runs MongoDB's official server, `mongodb-mcp-server` version 3.4.0, pinned so it can't change between a rehearsal and the real thing. Its read-only mode removes every tool that writes; the manifest also switches off tools that connect to other servers, export files or search MongoDB's own knowledge service, and turns off its usage reporting.

Each launcher starts a program that's already installed on your computer, so the files stay small. On Windows they start it through `cmd.exe`, because those programs install as `.cmd` files.

## If it doesn't work

- **The extension shows an error.** Choose **Configure** beside it on the Extensions page: the message says what's missing, such as Data API builder not being installed, or an empty connection string.
- **Newly installed software isn't found.** Quit the Claude app completely and reopen it, so it sees the updated `PATH`.
- **A certificate error from SQL Server.** Add `TrustServerCertificate=True` to the connection string, or install the server's certificate.
- **A slow first start.** MongoDB's server downloads itself the first time. Run the question once before you need it.

MongoDB also publishes [its own desktop extension](https://github.com/mongodb-js/mongodb-mcp-server/releases), with more settings.
