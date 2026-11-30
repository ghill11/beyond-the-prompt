# Techniques

The live session shows a few habits inside its demos. These are the rest: what each one is, and when to reach for it.

Every example uses Claude Code, either in the desktop app's Code tab or in a terminal. Where the two differ, both ways are given. Desktop shortcuts are for Windows; on a Mac, press Cmd where they say Ctrl.

## Plan and steer

| Technique | What it is, and when | How |
| --- | --- | --- |
| Plan mode | Claude explores and proposes a plan, and edits nothing until you approve. Use it before any larger change: fixing a plan is cheaper than fixing code. | **Desktop:** choose Plan in the mode menu under the prompt box (Ctrl+Shift+M). Shift+Tab doesn't cycle modes there. **Terminal:** Shift+Tab until it shows `plan mode on`, or start the prompt with `/plan`. |
| Edit the plan | Change the plan itself, before any code is written. Use it when the plan is close but not right. | **Terminal:** Ctrl+G opens the plan in your text editor. Or choose "No, keep planning" and say what to change. **Desktop:** say what to change before you approve. |
| "Interview me" | Claude asks you questions until the task is clear, then writes it down. Use it when you know what you want, but not every detail. | **Either:** "Interview me about this feature until nothing is ambiguous, then write the spec to SPEC.md." Then build from `SPEC.md` in a fresh session. |
| `/goal` | You set a finish line, and Claude keeps working, turn after turn, until a second model judges it reached. Use it for long work with an end you can check. | **Either:** `/goal all tests in tests/ pass, or stop after 20 turns`. The judge reads only the conversation, not your files, so say how Claude should prove it. Judging costs extra tokens. `/goal clear` stops it. |

## Think harder, or less

| Technique | What it is, and when | How |
| --- | --- | --- |
| Effort | How much reasoning Claude spends on each step. Lower is faster and cheaper. Higher is for hard problems. | **Desktop:** the effort menu (Ctrl+Shift+E), or the model picker. **Terminal:** `/effort` followed by `low`, `medium`, `high`, `xhigh` or `max`. The levels on offer depend on the model. |
| `ultrathink` | One word anywhere in a prompt asks for deeper reasoning on that turn only. Use it for one hard question, without changing the session's effort. | **Either.** In recent versions it also raises that one turn to `xhigh` effort. Phrases such as "think hard" are now plain text, not keywords. |

## Watch the budget

| Technique | What it is, and when | How |
| --- | --- | --- |
| A status line | A line at the bottom of the terminal showing what you choose, such as the model and how full the context is. Set it once. | **Terminal:** `/statusline show the model and the context percentage`. **Desktop:** the Context card (next row) already shows the percentage. |
| The session details panel | Cards beside the chat. **Environment:** where the session runs, and its Remote Control switch. **Changes:** what the session changed. **Context:** how full the window is. Open it for the breakdown. | **Desktop** only. In the terminal, `/context` gives the breakdown. |

## Undo, or ask on the side

| Technique | What it is, and when | How |
| --- | --- | --- |
| Rewind | Go back to before a turn: the code, the conversation, or both. You can also summarize from a point to free space. Use it when an approach failed. | **Terminal:** Esc twice with an empty prompt, or `/rewind`. **Desktop:** the desktop docs don't cover rewind, so commit before a risky step. Rewind doesn't undo what shell commands did to files Claude never edited, so it's no substitute for git. |
| `/btw` | A side question about the session that doesn't join the main conversation. Use it for a quick "wait, what does this function do?" | **Desktop:** Ctrl+; opens a side chat, or type `/btw`. **Terminal:** `/btw` followed by the question. |

## Work in parallel

| Technique | What it is, and when | How |
| --- | --- | --- |
| Parallel sessions | Several sessions at once, each on its own task. | **Desktop:** + New in the sidebar (Ctrl+N). Alt+click a session to see two side by side. **Terminal:** open another terminal. |
| Worktrees | A separate checkout of the repository for each session, so their edits can't collide. Needs git. | **Desktop:** turn on Worktree before you start the session. **Terminal:** `claude -w fix-report` works in `.claude/worktrees/fix-report/`, on a new branch. Add `.claude/worktrees/` to `.gitignore`. A fresh checkout has no `.env` and no installed packages. |

## Check the result

| Technique | What it is, and when | How |
| --- | --- | --- |
| The built-in browser | A browser pane inside the app, with a clean profile and none of your saved logins. Claude can start your dev server there and check its own change. | **Desktop:** Ctrl+Shift+B. **Terminal:** none built in. A browser MCP server, such as Playwright's, gives Claude one. |
| The diff pane | Every change in the session, line by line. Use it to review before you commit. | **Desktop:** Ctrl+Shift+D, or click the line counts (such as +12 -1) in the Changes card. Click the + beside a line to comment, then Ctrl+Enter sends all your comments. **Terminal:** `/diff`. |

## Script it, or leave the desk

| Technique | What it is, and when | How |
| --- | --- | --- |
| Headless `claude -p` | Runs one prompt, prints the answer, and exits. Use it in scripts, git hooks and CI. | **Terminal** only: `claude -p "Summarize the changes since yesterday"`. Pipe input in: `git diff \| claude -p "list any typos"`. A `-p` run shows no trust dialog and no MCP approval prompt, so use it only in folders you trust. **Desktop:** not available. |
| Remote control | Continue a session from your phone or another browser. It still runs on your computer, which has to stay on. | **Desktop:** the Remote Control switch in the Environment card, or `/remote-control`. **Terminal:** `/remote-control` (or `/rc`). Run it again for the link and a QR code. Open it in the Claude app or at claude.ai/code. Needs a Pro, Max, Ultra, Team or Enterprise plan, not an API key. On Team and Enterprise, an Owner turns it on first. |

## Other tools

Codex and Copilot have their own versions of several of these:

- **Codex:** `/plan`, `/goal` and `/side` (a side chat) in the app, and `codex exec` to run one prompt from a script.
- **Copilot CLI:** Shift+Tab cycles between standard, plan and autopilot modes.

Sources, all checked November 2026:

- **Claude Code:** [desktop app](https://code.claude.com/docs/en/desktop), [permission modes](https://code.claude.com/docs/en/permission-modes), [best practices](https://code.claude.com/docs/en/best-practices), [effort and ultrathink](https://code.claude.com/docs/en/model-config), [/goal](https://code.claude.com/docs/en/goal), [status line](https://code.claude.com/docs/en/statusline), [rewind](https://code.claude.com/docs/en/checkpointing), [worktrees](https://code.claude.com/docs/en/worktrees), [claude -p](https://code.claude.com/docs/en/headless), [remote control](https://code.claude.com/docs/en/remote-control), [commands](https://code.claude.com/docs/en/commands)
- **Codex:** [slash commands](https://learn.chatgpt.com/codex/reference/slash-commands), [non-interactive mode](https://learn.chatgpt.com/codex/non-interactive-mode)
- **Copilot:** [CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)

---

Checked against each tool's docs in November 2026. These tools change monthly, so check each tool's docs for your version.
