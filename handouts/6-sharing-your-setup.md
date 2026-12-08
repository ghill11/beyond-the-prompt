# Sharing your setup: from a Project to a folder

Everything set up in the first half of the session (your instructions, a skill, connectors) lives in **your account**. It follows you to the web, the desktop app and your phone. It doesn't follow your teammates. This handout compares two ways to share a setup.

## Sharing a Project

A Project keeps instructions and files together, and Claude uses them in every chat in that Project. Sharing one depends on your plan:

- **Only on Team and Enterprise plans.** On the individual plans (Free, Pro, Max and Ultra), Projects are yours alone. ([Anthropic](https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing))
- **Two levels of access.** *Can view* lets a teammate see the instructions and files and chat in the Project. *Can edit* also lets them change the instructions and files.
- **Public or private.** On those plans a Project is either visible to everyone in your organization or only to the people you invite.
- **Chats stay private.** Each person's chats in a shared Project are theirs. To show someone a conversation, you share that chat separately, as a read-only snapshot. ([Anthropic](https://support.claude.com/en/articles/10593882-share-and-unshare-chats))
- **One catch.** Projects made with the new version of Projects, in beta, can't be shared at all.
- **Admins decide.** Your organization's owners can turn Project sharing off.

## Sharing a folder

In the Code tab, Claude works in a folder on your computer, and it reads its setup from plain text files in that folder. Put the folder in a GitHub repository, and everyone who downloads it gets the same setup.

| The setup | In your account | As a file in the project folder |
| --- | --- | --- |
| Instructions | Settings, **Instructions**, or a Project's instructions | `CLAUDE.md` |
| Skills | **Customize**, **Skills** | `.claude/skills/<name>/SKILL.md` |
| Connectors | **Customize**, **Connectors** | `.mcp.json`, which names a key but never holds it |
| Rules that block actions | A connector's **Tool permissions** | `.claude/settings.json`: one line, `"deny": ["Edit(/data/sales.csv)"]`, stops Claude editing that file however it's asked |

What a folder in GitHub adds:

- **Any plan.** A GitHub repository, public or private, costs nothing, and teammates can use whichever Claude plan they have.
- **History.** Every change is saved with who made it, when, and why. You can see what the setup looked like last month, and undo a change that made things worse.
- **Review.** A teammate can propose a change, and someone else approves it before it takes effect, just as with code.
- **Other tools.** The same files work in several AI tools. Skills are an open standard (see [Break it up](7-break-it-up.md)).

## A starter folder

The session's last demo opened [`demos/starter-project`](../demos/starter-project/), about the smallest useful setup:

```
starter-project/
├── CLAUDE.md                      the rules, read at the start of every session
├── readme.md                      what the project is
├── style-guide.md                 how to write for students
└── .claude/skills/eli5/SKILL.md   a skill, kept in the folder
```

Two lines of its `CLAUDE.md` show the difference between *always* and *when needed*:

- **`@readme.md`**: the `@` pulls that whole file in at the start of every session. Ask "What is this project?" and Claude answers without opening anything.
- **`style-guide.md`**, named with no `@`: Claude opens it only when a task calls for it, such as writing a note for students. Until then it takes no room in the context window (see [Context](5-context.md)).

The first time you open the folder in the Code tab, the app asks whether you trust it. A folder's files tell Claude what to do, so look through them first, then say yes.

## An example

`riverbend-reports` is a private GitHub repository for the fictional coffee chain. Its setup is all files: a short `CLAUDE.md`, two rule files, a skill, settings, and an `.mcp.json` that connects GitHub and the two databases. Asked for the history of its setup files, Claude listed every change with its date and description:

```
7f368bf Deny edits to data/sales.csv in settings
fc2f452 Add read-only SQL Server and MongoDB MCP servers
c74566a Ignore personal settings
8ecf267 Riverbend Reports sample project for the MCP demo
```

That history is something a shared Project doesn't keep.

## Keep keys and personal things out

- **Keys never go in the files.** A connector file names a key, like `${GITHUB_PAT}`, and each person keeps the real value on their own computer, in an environment variable. The file is then safe to share. There's an example below.
- **Personal preferences stay personal.** Your tone and habits belong in your own settings, or in a `CLAUDE.local.md` file that isn't shared.
- **Shared files are a team's instructions.** Review changes to them the way you'd review a change to code.

This is the GitHub part of `riverbend-reports`' `.mcp.json`. It names the key, `${GITHUB_PAT}`, but doesn't hold it, and it lets Claude only read issues and code:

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

## Where this leads

Session 4, **From Agent to Team**, starts where this ends: a whole team of AI agents, each defined by a file in one GitHub repository.

---

Checked December 2026. Plans and menus change; check Anthropic's help center for yours.
