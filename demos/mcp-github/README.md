# Demo: GitHub through MCP

In the session, an agent answered a question that needs two sources at once:

> Which open issue is about the weekly report, and which file would fix it?

The issues live on GitHub. The code lives in the project folder. The agent read the issues through GitHub's MCP server, then found the cause in the local code: a date format in `sql/weekly_totals.sql` that puts January 1 to 3 in "week 00".

The demo repository is private, so here's how to do the same with a repository of your own. The full background is in [MCP basics](../../handouts/mcp-basics.md).

## Before and after

The session asked the same question twice, in the same project:

| | Folder | What the agent could do |
| --- | --- | --- |
| [Before](sample-runs/1-before.md) | `demos/claude-md-split/after`: the project, no connection | Search the folder. It tried the GitHub command-line tool, which needed approval, and ended with "I couldn't see the GitHub issues." |
| [After](sample-runs/2-after.md) | The same project, plus the `.mcp.json` below | Read the issues through GitHub's MCP server, then the code from the folder. It named issue 1 and the exact line to fix. |

The difference between the two folders is the whole lesson: one short config file, and a read-only token kept outside it. Each sample shows every step the agent took.

## Set it up on your own repository

1. **Make a fine-grained token** on GitHub: Settings, Developer settings, Personal access tokens, Fine-grained tokens, Generate new token.
   - **Repository access:** Only select repositories. Pick the one you'll use.
   - **Permissions:** Contents, read-only. Issues, read-only. Also Metadata, read-only, if the form doesn't add it for you.
   - **Expiration:** short.
2. **Save the token as an environment variable named `GITHUB_PAT`.** On Windows, open "Edit environment variables for your account" and add it under your user variables. Then quit and reopen the Claude desktop app, or open a new terminal, so it sees the new variable.
3. **Copy [`.mcp.json`](.mcp.json) into the root of your project.** It names the variable; it never holds the token, so it's safe to commit.
4. **Start a new Claude Code session in that folder,** approve the `github` server when asked, and run `/mcp`. The server should show as connected.
5. **Ask a question that needs both sides,** such as "Which open issue is about the login page, and which file would fix it?"

## What the config does

```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${GITHUB_PAT}",
        "X-MCP-Toolsets": "issues,repos",
        "X-MCP-Readonly": "true"
      }
    }
  }
}
```

- `${GITHUB_PAT}` is filled in from your environment when the session starts.
- `X-MCP-Toolsets` limits the server to issue and repository tools, and `X-MCP-Readonly` to the read-only ones. Least privilege, written into the config.
- Pick your own variable name if you like, but not `GITHUB_TOKEN` or `GH_TOKEN`: Claude Code sends some well-known credential names to remote servers as empty values.

## If it doesn't connect

- `/mcp` shows the server's status and any error.
- The app reads environment variables when it starts. Quit it completely and reopen it after setting `GITHUB_PAT`.
- If the server stays pending, run `claude` once in a terminal in that folder and approve it there.
