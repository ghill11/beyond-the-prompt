# From request to rule

Every instruction you give an AI agent lives somewhere. Where it lives decides three things:

- **How long it lasts:** one message, one session, or every session from now on.
- **Who it applies to:** just you, everyone on the project, or you in every project.
- **How strong it is:** a **request** the model weighs, or a **rule** the tool enforces.

A prompt is the weakest and shortest-lived place for an instruction. Professional-grade work moves instructions into files that are committed, reviewed and shared, and moves the ones that must never fail into settings and hooks.

## The levels, in Claude Code

| Where the instruction lives | Lasts | Applies to | Strength |
| --- | --- | --- | --- |
| A prompt | One turn | You | Request |
| The conversation: plan mode, `/model`, `/effort` | One session | You | Request |
| `~/.claude/CLAUDE.md` | Every session | You, in every project | Request |
| `CLAUDE.md` in the project, plus `.claude/rules/` | Every session | Everyone on the project | Request |
| `CLAUDE.local.md` in the project | Every session | You, in this project | Request |
| Memory that Claude Code saves | Until pruned | You | Request, and written automatically |
| Skills: `.claude/skills/<name>/SKILL.md` | Loaded when relevant | The team, or you | Request |
| Agent files: `.claude/agents/<name>.md` | Whenever that agent runs | The team | Request, except the `tools` line, which is enforced |
| Permissions in `.claude/settings.json` | Always | The team, or you | **Rule** |
| Hooks in `.claude/settings.json` | Always | The team, or you | **Rule** |

Everything above the permissions row is a request. The model reads it, weighs it, and usually follows it. Permissions and hooks are rules: code enforces them, whatever the model decides.

Above all of these, an organization can install managed settings and a managed `CLAUDE.md` that nobody on the machine can override. Company-wide rules belong there.

## Each level, briefly

**The prompt and the conversation.** Good for one-off direction. Plan mode (Shift+Tab) makes the agent propose before it acts, and Ctrl+G opens the plan in your editor so you can change it directly. Ask the agent to "interview me until nothing is ambiguous" before a big task. Gone when the session ends.

**Instruction files.** Three scopes:

- `~/.claude/CLAUDE.md` holds your personal preferences for every project.
- The project's `CLAUDE.md` (or `.claude/CLAUDE.md`) holds the team's conventions. Commit it.
- `CLAUDE.local.md` holds your personal notes for this project only. Add it to `.gitignore`.

`.claude/rules/` holds rules that apply only to matching files. Give a rule a `paths:` list in its frontmatter, and it loads only when the agent touches a matching file: one rule file for Python, another for SQL. Use `@path/to/file.md` to pull in a file that already exists instead of copying it, though an imported file still loads in every session. To keep files lean and load material only when it's needed, see [context-habits.md](context-habits.md).

Using more than one tool? Many tools read `AGENTS.md`. Claude Code reads it on its own only when there's no `CLAUDE.md`. Otherwise, put the shared instructions in `AGENTS.md` and add the line `@AGENTS.md` to `CLAUDE.md`.

**Memory.** Claude Code saves things it learns about you and your project, in `~/.claude/projects/<project>/memory/` on your machine. Review them with `/memory` now and then: delete what's wrong, and move what's right into `CLAUDE.md`, where the whole team gets it.

**Skills.** A folder with a `SKILL.md` and anything else it needs: scripts, templates, reference files. Only the skill's name and description sit in the context until the task calls for it. Good for procedures you need sometimes, not always.

**Agent files.** A short file per role, each with its own instructions, its own tools and its own model. The instructions are requests, but the `tools` line is enforced: an agent without the Write tool can't write files. Session 4, "From Agent to Team," builds a small team of agents from files like these.

**Permissions.** `.claude/settings.json` can allow commands so the agent doesn't ask every time, and deny files or commands outright:

```json
{
  "permissions": {
    "allow": ["Bash(python -m unittest *)"],
    "deny": ["Read(/.env)"]
  }
}
```

A deny rule holds however the agent is asked. That makes it the right place to keep secrets out of the conversation.

**Hooks.** Scripts that run at set moments, every time: before a tool runs, after it runs, when the agent tries to finish. Session 4 covers them in depth, and its repo has a hooks primer.

## When a request keeps failing, move it down

| If the instruction is about... | Put it in |
| --- | --- |
| Judgment, style or preference | An instruction file |
| Something needed only for some tasks or some files | A skill, or a rule in `.claude/rules/` |
| Something that must never happen, such as reading secrets or running a destructive command | A permissions deny rule |
| Something that must always happen, such as tests, a review or formatting | A hook |

You've found a candidate for a rule when you've corrected the same thing twice.

## Commit it, or keep it personal

| Commit with the project | Keep personal |
| --- | --- |
| `CLAUDE.md` | `CLAUDE.local.md` |
| `.claude/settings.json` | `.claude/settings.local.json` |
| `.claude/agents/`, `.claude/skills/`, `.claude/rules/`, `.claude/hooks/` | `~/.claude/` (your settings, skills and agents for every project) |
| `.mcp.json` (the project's MCP servers) | |

Committed files get versioned, reviewed and shared, so everyone on the project gets the same agent. That's what makes this professional-grade rather than one person's clever prompt.

## Same ideas, other tools

The levels are the same everywhere. Only the file names change.

| Concept | Claude Code | OpenAI Codex | Cursor | Google Antigravity | GitHub Copilot |
| --- | --- | --- | --- | --- | --- |
| Project instructions | `CLAUDE.md` (or `AGENTS.md`, if there's no `CLAUDE.md`) | `AGENTS.md` | `.cursor/rules/*.mdc`, `AGENTS.md` | `AGENTS.md`, `GEMINI.md` | `.github/copilot-instructions.md`, `AGENTS.md` |
| Your instructions for every project | `~/.claude/CLAUDE.md` | `~/.codex/AGENTS.md` | User Rules, in Cursor's settings | `~/.gemini/GEMINI.md` or `~/.gemini/AGENTS.md` | `~/.copilot/copilot-instructions.md` (CLI and VS Code) |
| Rules for some files only | `.claude/rules/*.md` with `paths:` | A nested `AGENTS.md` in that folder | `.mdc` rules with `globs:` | `.agents/rules/*.md` with `trigger: glob` and `globs:` | `.github/instructions/*.instructions.md` with `applyTo:` |
| Allow and deny | `permissions` in `.claude/settings.json` | Sandbox and approval settings in `config.toml`. Command rules in `.codex/rules/` (experimental). | `.cursor/permissions.json` (allow lists). The CLI's `.cursor/cli.json` can also deny. | CLI: allow, ask and deny lists in its settings. App: permission presets. | CLI: `--allow-tool` and `--deny-tool`. VS Code: `chat.tools.terminal.autoApprove`. |
| Custom agents | `.claude/agents/*.md` | `.codex/agents/` (TOML files) | `.cursor/agents/*.md` | `.agents/agents/*.md` | `.github/agents/*.agent.md` |
| Skills (`SKILL.md` folders) | `.claude/skills/` | `.agents/skills/` | `.cursor/skills/`, `.agents/skills/` | `.agents/skills/` | `.github/skills/`, `.agents/skills/` |
| Hooks | `hooks` in `.claude/settings.json` | `.codex/hooks.json`. Each hook must be trusted before it runs. | `.cursor/hooks.json` | `.agents/hooks.json` | `.github/hooks/*.json` (in preview in VS Code) |
| Summarize, or start fresh | `/compact`, `/clear` | CLI: `/compact`, `/new` | `/summarize`. CLI: `/clear`. | Compacts automatically. CLI: `/clear`. | `/compact`, `/clear` |
| Project MCP servers | `.mcp.json` | `.codex/config.toml` | `.cursor/mcp.json` | `.agents/mcp_config.json` | `.vscode/mcp.json` or `.mcp.json` |

A few things worth knowing:

- **The tools are converging.**
  - `AGENTS.md` and `SKILL.md` folders are the closest thing to a shared standard.
  - Copilot also reads `CLAUDE.md`, `.claude/skills/` and, in its CLI, the hooks in `.claude/settings.json`.
  - Cursor reads `.claude/agents/` and `.claude/skills/`.
  - A team that uses several tools can keep one set of files.
- **Every tool on this list now has hooks.** Each gives a chance to act before a tool runs, after it runs, and when the agent stops, though the event names differ. Session 4's hooks primer applies to all of them.
- **Codex's "rules" are command policies, not instructions.** Its instructions live in `AGENTS.md`.
- **Gemini CLI has been replaced by Antigravity CLI for most accounts** (June 2026). If you still use Gemini CLI, its files are `GEMINI.md` and `.gemini/settings.json`, and it compacts with `/compress`.

Sources, all checked November 2026:

- **Claude Code:** [memory and instructions](https://code.claude.com/docs/en/memory), [hooks](https://code.claude.com/docs/en/hooks)
- **Codex:** [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [hooks](https://learn.chatgpt.com/docs/hooks)
- **Cursor:** [rules](https://cursor.com/docs/context/rules), [hooks](https://cursor.com/docs/agent/hooks)
- **Antigravity:** [rules](https://antigravity.google/docs/rules), [hooks](https://antigravity.google/docs/hooks)
- **Copilot:** [custom instructions](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions), [hooks](https://docs.github.com/en/copilot/reference/hooks-reference)

---

Checked against Claude Code 2.1.312 in November 2026. These tools change monthly, so check each tool's docs for your version.
