# Before: the same project, no connection

The question needs GitHub's issues and the project's code. This folder has the code but no MCP connection, so the agent can't see the issues. Its attempts to reach GitHub some other way, through the GitHub command-line tool, needed approval and were refused.

- **Folder:** `3-split/ (demos/riverbend/3-split in this repo; it was named after/ when this was recorded)`
- **Recorded:** December 1, 2026, with Claude Code 2.1.317 in the terminal (`claude -p`). The live demo asks the same question in the desktop app.
- **Time:** 15 seconds
- Internal steps where the agent loaded tool definitions are left out. Long results are trimmed.

## What the agent did

### 1. `PowerShell`

```json
{
  "command": "gh issue list --state open 2>$null; Get-ChildItem -Recurse -File | Where-Object { $_.FullName -notmatch '\\\\.git\\\\' } | Select-Object -ExpandProperty FullName",
  "description": "List open GitHub issues and project files"
}
```

Refused or failed:

```
Command contains a UNC path that could trigger network requests
```

### 2. `Glob`

```json
{
  "pattern": "**/*"
}
```

Result:

```
riverbend/__init__.py
riverbend/load.py
riverbend/report.py
riverbend/__main__.py
sql/schema.sql
sql/weekly_totals.sql
tests/__init__.py
tests/test_report.py
data/sales.csv
README.md
docs/data-dictionary.md
docs/report-format.md
CHANGELOG.md
CLAUDE.md
.claude/rules/python.md
.claude/rules/sql.md
.claude/skills/release/SKILL.md
.claude/skills/release/deploy.md
.gitignore
.claude/settings.json
```

### 3. `Bash`

```json
{
  "command": "gh issue list --state open 2>&1; git remote -v",
  "description": "List open GitHub issues and git remotes"
}
```

Refused or failed:

```
This Bash command contains multiple operations. The following part requires approval: gh issue list --state open
```

### 4. `Grep`

```json
{
  "pattern": "(?i)issue|todo|fixme|bug|#\\d+",
  "output_mode": "content"
}
```

Result:

```
.claude/rules/python.md:22:- Every bug fix gets a test that fails before the fix and passes after it.
.claude/skills/release/SKILL.md:9:   - PATCH: bug fixes that don't change the report's output.
```

### 5. `Bash`

```json
{
  "command": "git remote -v",
  "description": "Show git remotes"
}
```

Result:

```
origin	https://github.com/ghill11/beyond-the-prompt.git (fetch)
origin	https://github.com/ghill11/beyond-the-prompt.git (push)
```

### 6. `Bash`

```json
{
  "command": "gh issue list --state open --repo ghill11/beyond-the-prompt",
  "description": "List open GitHub issues for the repo"
}
```

Refused or failed:

```
This command requires approval
```

## The answer

I couldn't find any open issues to check, so I can't tell you which one is about the weekly report.

- **No issues in the project folder.** There's no issues file, and nothing in the code or docs mentions an issue, a TODO or a known bug.
- **I couldn't see the GitHub issues.** The repository's remote is `ghill11/beyond-the-prompt` on GitHub, but the command that lists its open issues (`gh issue list`) needs your approval, and the approval prompt didn't go through.

To get an answer, you can:

1. **Approve the command.** Allow `gh issue list --state open --repo ghill11/beyond-the-prompt` and I'll match the issue to the code.
2. **Paste the issue's text here.**

These files are the likely places a report fix would go, but I won't know which one until I've read the issue:

- `riverbend/report.py` builds the report.
- `sql/weekly_totals.sql` has the weekly query.
- `docs/report-format.md` defines the report's output format. The project's `CLAUDE.md` calls that format a contract with the finance team's spreadsheet, and it has to be read before changing anything the report prints.
