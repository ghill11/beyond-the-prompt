# Demo: one project, three stages

The same small project three times: a weekly sales report for Riverbend Coffee, a fictional coffee chain with three stores. The code, data and docs are identical in all three folders. Only the instructions differ.

| Folder | Instructions | What it shows |
| --- | --- | --- |
| `1-start` | None | The baseline: what Claude holds before you add anything |
| `2-one-file` | One `CLAUDE.md`, 230 lines | The kind of instruction file that grows over a year. Every line loads into every session, whatever the task. |
| `3-split` | A 21-line `CLAUDE.md`, two rule files and a skill | The same instructions, nothing lost, split so each part loads only when it's needed |

In the session, each folder was opened in the Claude desktop app's Code tab, in a new session, and the context view was read before typing anything. See [Context](../../handouts/4-context.md) for how to open it.

## Try it

1. Download this repository (the green **Code** button on GitHub, then **Download ZIP**) and unzip it.
2. In the Claude desktop app, open the **Code** tab and start a new session in `demos/riverbend/1-start`.
3. Before typing, open the context view and note the total.
4. Start new sessions in `2-one-file` and `3-split`, and compare. Look for the row for the project's `CLAUDE.md`.

Your own settings load too: your preferences, skills and connectors, and any `CLAUDE.md` in your user folder. Compare only the rows for the project's files, or turn your own extras off first.

## What we measured

Claude Code 2.1.312, November 2026, in a fresh session:

| | Loads at the start | Tokens |
| --- | --- | --- |
| `2-one-file` | `CLAUDE.md` | 4,300 |
| `3-split` | `CLAUDE.md` | 308 |
| | `README.md`, imported by `CLAUDE.md` | 246 |
| | The `release` skill's name and description | about 50 |
| | **Total** | **about 600, roughly 86% less** |

The same `CLAUDE.md` measured about 3,800 tokens in Claude Code 2.1.330. Numbers move a little from version to version, so measure your own.

## Where each part of the big file went

| Part of `2-one-file/CLAUDE.md` | In `3-split` | When it loads now |
| --- | --- | --- |
| About this project | `CLAUDE.md`, shortened | Every session |
| About me | Out of the project. Personal preferences belong in your own settings. | Only in your sessions |
| Setup | Deleted. The README is the one source now, imported with `@README.md`. The old copy had drifted: it said Python 3.9 and mentioned a `requirements.txt` that doesn't exist. | Every session, because imports load at the start |
| Folder layout, how the code works | Deleted. Claude can see the folders and read the code, and a written copy drifts. | Never |
| Python style, testing | `.claude/rules/python.md`, for files in `riverbend/` and `tests/` | When Claude works on a Python file |
| SQL style | `.claude/rules/sql.md`, for files in `sql/` | When Claude works on a SQL file |
| Data dictionary, report format | A line in `CLAUDE.md` saying when to read `docs/data-dictionary.md` or `docs/report-format.md` | When Claude decides to read them |
| Releasing, deploying | The `release` skill: the steps in `SKILL.md`, the deploy runbook beside it in `deploy.md` | The description, always. The steps, when the skill is used. |
| "Never commit a database file" | A line in `.gitignore` | Always, and git enforces it |
| Troubleshooting notes, "Important reminders" | Deleted. One-off fixes, and rules repeated in capitals. | Never |

## Things to point out

- **Drift.** The old setup section and the README disagree about the Python version. Which is right? Claude can't tell either. One copy of each fact fixes that.
- **Shouting.** "Important reminders" repeats six rules in capitals. Repeating a rule louder is a sign it isn't working.
- **A pointer has to say when.** Claude opens a pointed-to file only if it decides to, so write "Before changing anything the report prints, read `docs/report-format.md`," not just a list of files.
- **Imports avoid copies, not size.** `@README.md` keeps one copy of the setup steps, but the README still loads at the start: that's the 246 in the table.

`3-split/.claude/settings.json` also holds one permission, a rule that stops Claude editing `data/sales.csv` however it's asked. Rules like that are session 4's subject.
