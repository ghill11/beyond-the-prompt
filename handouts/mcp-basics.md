# MCP basics

An agent knows only two things: what's in its context window, and what its tools can reach. MCP, the Model Context Protocol, is an open standard for plugging more tools and data into an agent. Its own docs compare it to a USB-C port: one standard plug, many devices.

The same MCP server works in Claude Code, Codex, Cursor, Antigravity and Copilot. Only the config file changes.

## The parts, in plain words

| Term | What it is | Example |
| --- | --- | --- |
| Host | The AI app you work in | Claude Code |
| Server | A program that offers tools and data to the host | GitHub's MCP server |
| Tool | An action the agent can call | `list_issues`, `get_file_contents` |
| Resource | Data the agent can read | A file, a database record |
| Prompt | A reusable template the server offers | A review checklist |

A server runs in one of two places:

- **Local:** a program on your machine that the host starts. Good for files, browsers and local databases.
- **Remote:** a service at a URL. You sign in with your browser, or send a token in a header.

## Where the config lives, in Claude Code

| Scope | File | Who gets it | Add it with |
| --- | --- | --- | --- |
| Local (the default) | `~/.claude.json`, under this project | You, in this project | `claude mcp add` |
| Project | `.mcp.json` in the project root | Everyone who clones the project | `claude mcp add --scope project`, or edit the file |
| User | `~/.claude.json`, top level | You, in every project | `claude mcp add --scope user` |

On Windows, `~/.claude.json` is `C:\Users\<you>\.claude.json`.

- **In a session,** `/mcp` lists each server, its status and its tools. Sign in to a server there, too.
- **From your shell,** `claude mcp list` does the same check.
- **The desktop app's Code tab** reads the same files as the terminal, in local sessions. It also offers a Connectors screen, and it loads the servers from the Claude chat app's `claude_desktop_config.json`.
- **Claude Code reads `.mcp.json` when a session starts.** After you edit it, start a new session.

## Keep tokens out of files

Never paste a token into a config file. Name an environment variable instead:

```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${GITHUB_PAT}"
      }
    }
  }
}
```

Claude Code fills in `${GITHUB_PAT}` from your environment when the session starts. The file holds a name, not a secret. It works in a server's `command`, `args`, `env`, `url` and `headers`, and `${NAME:-fallback}` supplies a default.

To set the variable:

- **Windows:** open "Edit environment variables for your account" and add it under your user variables.
- **macOS or Linux:** export it in your shell profile.
- **The desktop app:** you can also save it in the local environment editor (the gear icon on your computer's entry in the environment menu). It's stored encrypted.

Two catches:

- **Apps read variables when they start.** After you set one, open a new terminal, or quit the desktop app completely and reopen it.
- **Pick a name of your own.** Claude Code won't send some well-known credentials to a remote server, such as `ANTHROPIC_API_KEY` or `NPM_TOKEN`: the server gets an empty value and turns you away. Use a name like `GITHUB_PAT`, then check in `/mcp` that the server connects.

`claude mcp add --header "Authorization: Bearer <token>"` works too, but it saves the token in plain text in `~/.claude.json`. Writing the entry yourself keeps it out.

## A shared `.mcp.json` for a team

Commit `.mcp.json`, and everyone on the project gets the same servers. Each person sets their own token on their own machine, so nobody shares a secret.

The first time a teammate starts a session, Claude Code asks them to approve each server in the file. If someone dismisses the prompt, `claude mcp reset-project-choices` brings it back.

GitHub's own setup guide says to keep `.mcp.json` out of git. That advice is for a file with the token pasted in. With `${GITHUB_PAT}`, there's nothing secret to keep out.

## Does every server eat your context?

Less than it used to. Claude Code defers MCP tools by default: at startup it loads only each tool's name and the server's instructions. A tool's full definition loads when Claude needs it. `/context` labels those tools as deferred or loaded on demand.

So adding a server is cheap, but not free:

- The names and instructions still load in every session.
- Every tool result lands in the window, like any file read. A list of 200 issues is a lot of text.
- Disconnect servers you don't use, with `/mcp` or `claude mcp remove`.

## Trust: a server is code running with your access

- **Use servers from people you trust.** A local server is a program running as you. A remote server can do whatever your token allows. Anthropic reviews the connectors in its directory against listing criteria, but doesn't security-audit any MCP server.
- **Give each token the least it needs:** one repository, read-only, a short expiry.
- **Read a project's `.mcp.json` before you approve it,** as you would a script. A `claude -p` run shows no approval prompt and loads it without asking.
- **Allow or deny tools like any other tool,** as `mcp__<server>__<tool>`:

```json
{
  "permissions": {
    "allow": ["mcp__github__list_issues", "mcp__github__issue_read"],
    "deny": ["mcp__github__merge_pull_request", "mcp__github__delete_file"]
  }
}
```

`mcp__github__*` matches every tool from the `github` server, and `mcp__github` on its own does too. `/mcp` shows each tool's full name. This is the request-to-rule table again: a deny rule holds however the agent is asked.

- **Approve servers in a file your team reviews,** when you'd approve them anyway. `enabledMcpjsonServers` in the project's `.claude/settings.json` approves the named servers from `.mcp.json`, and allow rules let their read tools run without asking:

```json
{
  "enabledMcpjsonServers": ["github", "sqlserver", "mongodb"],
  "permissions": { "allow": ["mcp__github", "mcp__sqlserver", "mcp__mongodb"] }
}
```

That's how the live demo ran without a prompt. It's safe only because each of those servers was already narrowed to read-only tools.

## Examples

### 1. GitHub (shown live)

GitHub runs an official remote server. Its tools read and write issues, pull requests and code.

1. **Make a fine-grained token.** On GitHub: Settings, Developer settings, Personal access tokens, Fine-grained tokens, Generate new token.
   - **Repository access:** Only select repositories. Pick one.
   - **Permissions:** Contents, read-only. Issues, read-only. Also Metadata, read-only, if the form doesn't add it for you.
   - **Expiration:** as short as the job.
2. **Save it as `GITHUB_PAT`,** as above.
3. **Add the entry above to `.mcp.json`.** The desktop app shows that file read-only, so edit it in another editor. Start a new session, approve the server, and run `/mcp`.
4. **Ask a question that needs both sides:** "Which open issue is about the weekly report, and which file would fix it?" The agent reads the issue through MCP and the code from your folder.

The session asked that question twice: once in the project with no connection, and once with this entry added. Both runs are in the GitHub demo's [sample runs](../demos/mcp-github/sample-runs/1-before.md), step by step.

To narrow the server itself, add two headers to the entry: `"X-MCP-Toolsets": "issues,repos"` and `"X-MCP-Readonly": "true"`. The server then offers only read tools for issues and code.

Every token can also read all public repositories. Least privilege narrows what it can reach, but never to zero.

### 2. Two databases, with security in layers (shown live)

The session asked one question that needs two very different databases: "Which store's sales dropped the most in November, and what are its customers complaining about?" Sales live in SQL Server, as tables and rows. Customer reviews live in MongoDB, as documents. Each has its own MCP server, and the agent used both in one answer.

What made it safe wasn't the model. It was four layers, each enforced by something else:

| Layer | SQL Server | MongoDB |
| --- | --- | --- |
| Read-only access | A login that can `SELECT` from one view and nothing else. The tables with personal data are denied outright. | A user with the built-in `read` role, on one database only |
| Keys outside the files | `@env('RIVERBEND_SQL')` in the server's config | `${RIVERBEND_MONGO}` in `.mcp.json` |
| A view instead of the tables | The server exposes one view. It joins the sales tables and leaves out every column with personal data. | Not needed here: the reviews hold no personal data. MongoDB has views too, for when they do. |
| Fewer tools | Microsoft's server offers three tools: describe, read and total. Create, update and delete are off. | `--readOnly` removes the writes, and `MDB_MCP_DISABLED_TOOLS` removes the rest the task doesn't need, such as connecting to another server |

- **SQL Server:** Microsoft's SQL MCP Server is part of [Data API builder](https://learn.microsoft.com/azure/data-api-builder/mcp/overview). It never runs SQL the model writes, and it can't join tables, which is exactly why the view exists. It needs the .NET 10 SDK, then `dotnet tool install --global Microsoft.DataApiBuilder`.
- **MongoDB:** the official [MongoDB MCP server](https://github.com/mongodb-js/mongodb-mcp-server) runs with `npx`. It sends usage data to MongoDB unless `MDB_MCP_TELEMETRY` is `disabled`. It wraps every result in a warning not to follow instructions found in the data, a reminder that data can carry text written by a stranger.
- **Pin versions** (`mongodb-mcp-server@3.4.0`), so a rehearsal and the real thing run the same code.

Asked for the loyalty members' email addresses, the agent gets nothing: the server has no such entity, and the login has no permission. The demo's [README](../demos/mcp-databases/README.md) has the made-up data, the setup scripts and the configs, to repeat it on your own servers.

### 3. A documentation server, with no sign-in

Anthropic hosts a server that searches the Claude Code docs. It needs no account and no token:

```
claude mcp add --transport http claude-code-docs https://code.claude.com/docs/mcp
```

Then ask: "Use the claude-code-docs server to find out what ENABLE_TOOL_SEARCH does." The answer comes from today's docs, not from what the model remembers. Microsoft runs a similar server for its own docs, at `https://learn.microsoft.com/api/mcp`, also with no sign-in.

### 4. A notes vault, through a community server

Community servers connect an agent to an Obsidian vault. One of them, `mcp-obsidian`, talks to Obsidian through the Local REST API community plugin:

1. In Obsidian, install and turn on the **Local REST API** plugin, and copy its API key.
2. Save the key as `OBSIDIAN_API_KEY`.
3. Add the server at **user** scope, since your notes are yours, not the team's. `claude mcp add-json --scope user obsidian` followed by this entry puts it in `~/.claude.json`, not in the project. It runs a local program, so it needs `uv` installed:

```json
{
  "command": "uvx",
  "args": ["mcp-obsidian"],
  "env": { "OBSIDIAN_API_KEY": "${OBSIDIAN_API_KEY}" }
}
```

Obsidian has to be running for it to work. A community server is someone else's code with access to every note, so read it before you run it, and deny its delete tool unless you need it.

## Same ideas, other tools

| Concept | Claude Code | OpenAI Codex | Cursor | Google Antigravity | GitHub Copilot |
| --- | --- | --- | --- | --- | --- |
| Project servers | `.mcp.json` | `.codex/config.toml`, in trusted projects only | `.cursor/mcp.json` | `.agents/mcp_config.json` | `.mcp.json`. VS Code also reads `.vscode/mcp.json`. |
| Your servers, every project | `~/.claude.json` | `~/.codex/config.toml` | `~/.cursor/mcp.json` | `~/.gemini/config/mcp_config.json` | CLI: `~/.copilot/mcp-config.json`. VS Code: your profile's `mcp.json`. |
| A token from an environment variable | `${NAME}` | `bearer_token_env_var`, or `env_http_headers` | `${env:NAME}` | No form documented. Use its built-in sign-in where offered, and keep a file with a token out of git. | `${NAME}` in `.mcp.json`. `${env:NAME}`, or a prompted `${input:id}`, in `.vscode/mcp.json`. |
| Choose which tools run | `mcp__<server>__<tool>` in permissions | `enabled_tools` and `disabled_tools` per server | Asks before each MCP tool by default | `mcp(server/tool)` in allow rules. Asks by default. | A `tools` list per server (CLI) |

A few things worth knowing:

- **Copilot CLI has GitHub's server built in.** No setup needed there.
- **Codex's config is TOML,** not JSON. Each server is a `[mcp_servers.<name>]` table.
- **Cursor's docs have moved.** cursor.com/docs now redirects to docs.grok.com, under the name Grok Build. The `.cursor/` paths are unchanged.

## The next question

Once an agent can reach your data, the hard questions change. What may it see? Who decides, and where is that written down? The answers start with least privilege: the narrowest token, the fewest tools, read-only by default, and a view instead of the tables. And anything a server fetches, such as an issue, a web page, a note or a customer review, can carry instructions written by a stranger. Session 4 closes on these questions.

Sources, checked November 2026, and the databases December 2026:

- **MCP:** [what MCP is](https://modelcontextprotocol.io/docs/getting-started/intro), [architecture](https://modelcontextprotocol.io/docs/learn/architecture)
- **Claude Code:** [connect to MCP servers](https://code.claude.com/docs/en/mcp-quickstart), [MCP reference](https://code.claude.com/docs/en/mcp), [permissions](https://code.claude.com/docs/en/permissions), [security](https://code.claude.com/docs/en/security), [desktop app](https://code.claude.com/docs/en/desktop)
- **GitHub:** [GitHub MCP server](https://github.com/github/github-mcp-server), [setup for Claude](https://github.com/github/github-mcp-server/blob/main/docs/installation-guides/install-claude.md), [remote server headers](https://github.com/github/github-mcp-server/blob/main/docs/remote-server.md), [fine-grained tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)
- **Codex:** [MCP](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)
- **Cursor:** [MCP](https://docs.grok.com/build/agents-window/mcp)
- **Antigravity:** [MCP](https://antigravity.google/docs/mcp)
- **Copilot:** [CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers), [VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
- **Databases:** [SQL MCP Server (Data API builder)](https://learn.microsoft.com/en-us/azure/data-api-builder/mcp/overview), [its read and write tools](https://learn.microsoft.com/en-us/azure/data-api-builder/mcp/data-manipulation-language-tools), [MongoDB MCP server](https://github.com/mongodb-js/mongodb-mcp-server), [its security practices](https://www.mongodb.com/docs/mcp-server/local-mcp/security-best-practices/)
- **Examples:** [Microsoft Learn MCP server](https://learn.microsoft.com/en-us/training/support/mcp), [mcp-obsidian](https://github.com/MarkusPfundstein/mcp-obsidian)

---

Checked against each tool's docs in November 2026. These tools change monthly, so check each tool's docs for your version.
