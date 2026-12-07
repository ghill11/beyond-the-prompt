# Demo: a database, connected by clicking

A desktop extension for the Claude desktop app: a `.mcpb` file you install from the app's settings. It connects Claude to a database of made-up data for Riverbend Coffee, a fictional coffee chain:

| File | Connects to | What Claude can see |
| --- | --- | --- |
| [`riverbend-sales.mcpb`](riverbend-sales.mcpb) | SQL Server | One view: units and revenue by store, product and month, September to November 2026. It also offers one tool that deletes, so there's something to block; the database refuses deletes either way. |

In the session, it was installed live ([Connectors](../../handouts/4-connectors.md) explains how), and then one question used it:

> Which Riverbend store's sales dropped the most in November, compared with October?

The answer: Riverside, down about a third.

## Why this is safe to show

What makes it safe is what Claude **can't** do, and none of it depends on the model behaving:

| Layer | What it means | Who enforces it |
| --- | --- | --- |
| A read-only login | The login can read one view and never change anything. | The database |
| A view, not the tables | The view joins the sales tables and leaves out every column with personal data. The same database holds loyalty members' emails and phone numbers; Claude can't see them. | The database |
| A key kept secret | The connection string goes into the extension's form, which stores it in Windows' Credential Manager, never in a file. | Your computer |
| A read-only server | The SQL Server configuration allows only reading. | The extension |

## Install it

You need your own SQL Server to point at, set up as below. Never use a server that holds real data.

1. **Install the software it needs:** the [.NET SDK](https://dotnet.microsoft.com/download), then Microsoft's Data API builder, from a terminal: `dotnet tool install --global Microsoft.DataApiBuilder`
2. **Open the Extensions page.** In the Claude desktop app: **Settings**, **Desktop app**, then **Manage** beside **Extensions**.
3. **Drag `riverbend-sales.mcpb` onto that page.** Choose **Install**, then **Install** again in the box that asks. Paste its key (below) into the field, and choose **Save**, then **Save** again. If its switch is off, turn it on. On Windows, double-clicking the file may not open the app.
4. **Ask the question above** in a new chat.

To change the connection string later, or to turn the extension off, open the same **Extensions** page.

## Set up the databases

1. **SQL Server.** Create an empty database, such as `riverbend_demo`. In it, run [`databases/setup/sqlserver-setup.sql`](databases/setup/sqlserver-setup.sql): the tables, three months of daily sales, the personal-data tables, and the one view. Then open [`databases/setup/sqlserver-reader.sql`](databases/setup/sqlserver-reader.sql), put a password of your own where it says `CHANGE-ME`, run it, and close it **without saving**. It creates the login that can read the view and nothing else.
2. **MongoDB, if you want the customer reviews too.** Run [`databases/setup/mongo-setup.js`](databases/setup/mongo-setup.js) and then [`databases/setup/mongo-reader.js`](databases/setup/mongo-reader.js) with `mongosh "<your connection string>" <file>`. The second asks for the new reader's password, so it never sits in a file. To connect Claude to it, use [MongoDB's own desktop extension](https://github.com/mongodb-js/mongodb-mcp-server/releases) with the reader's connection string.
3. **Your connection strings** look like these:
   - SQL Server: `Server=<your server>;Database=riverbend_demo;User Id=riverbend_reader;Password=<password>;Encrypt=True;TrustServerCertificate=True`. Leave out `TrustServerCertificate=True` if your server has a proper certificate.
   - MongoDB: `mongodb://riverbend_reader:<password>@<your server>:27017/riverbend?authSource=riverbend`. If the password has symbols, URL-encode them.

## What's inside

A `.mcpb` file is a ZIP with a `manifest.json` that tells Claude what to run and what to ask for. The source folder sits beside the file:

- [`riverbend-sales/`](riverbend-sales/): the manifest, a small launcher, and [`dab-config.json`](riverbend-sales/dab-config.json), which exposes one entity (the view) with `read` permission only. Data API builder won't run free-form SQL and can't join tables, which is why the view exists.

The launcher starts a program that's already installed on your computer, so the file stays small. On Windows it starts it through `cmd.exe`, because Data API builder installs as a `.cmd` file.

## If it doesn't work

- **The extension shows an error.** Choose **Configure** beside it on the Extensions page: the message says what's missing, such as Data API builder not being installed, or an empty connection string.
- **Newly installed software isn't found.** Quit the Claude app completely and reopen it, so it sees the updated `PATH`.
- **A certificate error from SQL Server.** Add `TrustServerCertificate=True` to the connection string, or install the server's certificate.
