# Demo: GitHub, connected through a file

In the session, GitHub was connected by clicking: an online connector, added in **Customize**, **Connectors** (see [Connectors](../../handouts/3-connectors.md)). That connection lives in your account, and it can read every repository your GitHub account can see.

This folder shows the other way: the connection as a file in the project, `.mcp.json`, using a key that can read one repository and nothing else. Use it when:

- **a team should share the connection.** The file goes into the project's repository, so everyone who downloads the project gets the same connection, each with their own key. That's the point of [Sharing your setup](../../handouts/5-sharing-your-setup.md).
- **the click-to-add connector doesn't work for you.** GitHub's own guide has said that setup isn't supported yet.

It works in the desktop app's **Code** tab, where Claude reads its setup from the project folder.

## Before and after

The session's sample project, `riverbend-reports`, is a private repository with three planted issues. Asked "Which open issue is about the weekly report, and which file would fix it?", Claude answered twice:

| | Folder | What Claude could do |
| --- | --- | --- |
| [Before](sample-runs/1-before.md) | The project, with no connection | Search the folder. It ended with "I couldn't see the GitHub issues." |
| [After](sample-runs/2-after.md) | The same project, plus the `.mcp.json` below | Read the issues through GitHub's server, then the code from the folder. It named issue 1 and the exact line to fix. |

## Set it up on your own repository

1. **Make a fine-grained token** on GitHub: **Settings**, **Developer settings**, **Personal access tokens**, **Fine-grained tokens**, **Generate new token**.
   - **Repository access:** only select repositories. Pick the one you'll use.
   - **Permissions:** Contents, read-only. Issues, read-only. Metadata, read-only, if the form doesn't add it for you.
   - **Expiration:** short.
2. **Save the token as an environment variable named `GITHUB_PAT`.** On Windows, open "Edit environment variables for your account" and add it under your user variables. Then quit the Claude desktop app completely and reopen it, so it sees the new variable.
3. **Copy [`.mcp.json`](.mcp.json) into the top folder of your project.** It names the variable and never holds the token, so it's safe to share and commit.
4. **Start a new Code tab session in that folder,** and approve the `github` connection when asked.
5. **Ask a question that needs both sides,** such as "Which open issue is about the login page, and which file would fix it?"

## What the file says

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

- `${GITHUB_PAT}` is filled in from your computer's environment when the session starts, so the key never sits in the file.
- `X-MCP-Toolsets` limits the connection to issues and repository contents, and `X-MCP-Readonly` to tools that only read. The token's own limits (one repository, read-only) are enforced by GitHub, whatever Claude decides.
- Pick your own variable name if you like, but not `GITHUB_TOKEN` or `GH_TOKEN`: Claude Code sends some well-known credential names to remote servers as empty values.

## If it doesn't connect

- Type `/mcp` in the session: it shows each connection's status and any error.
- The app reads environment variables when it starts. Quit it completely and reopen it after setting `GITHUB_PAT`.
