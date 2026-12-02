# After: the same project, with a GitHub connection

The same question, in the same project with one addition: a .mcp.json entry for GitHub's MCP server, using a read-only token kept in an environment variable. The agent reads the issues through the server and the code from the folder.

- **Folder:** `riverbend-reports (the same project plus .mcp.json and .claude/settings.json)`
- **Recorded:** December 1, 2026, with Claude Code 2.1.317 in the terminal (`claude -p`). The live demo asks the same question in the desktop app.
- **Time:** 17 seconds
- Internal steps where the agent loaded tool definitions are left out. Long results are trimmed.

## What the agent did

### 1. `Bash`

```json
{
  "command": "git remote -v",
  "description": "Show git remotes"
}
```

Result:

```
origin	https://github.com/ghill11/riverbend-reports.git (fetch)
origin	https://github.com/ghill11/riverbend-reports.git (push)
```

### 2. `mcp__github__list_issues`

```json
{
  "owner": "ghill11",
  "repo": "riverbend-reports",
  "state": "OPEN",
  "fields": [
    "number",
    "title",
    "body",
    "labels"
  ]
}
```

Result:

```
{"issues":[{"body":"Main St started taking gift cards on November 15, and its exports now include `payment = gift`. The data dictionary still lists only card, cash and app.","labels":["documentation"],"number":3,"title":"Document the gift card payment type"},{"body":"The Riverside export for November 20 has `units = -1` on a refunded latte. It loaded as a sale of -1, with no warning./n/nDecide whether refunds belong in weekly revenue at all. Either way, a negative count shouldn't slip in silently when an export is loaded.","labels":["bug"],"number":2,"title":"Refunds load as negative sales"},{"body":"The Monday report for the first week of 2027 showed two rows for every store: `2027-W00` for Friday, January 1 through Sunday, January 3, and `2027-W01` for the rest of the week./n/nFinance's spreadsheet expects one row per store per week, with weeks numbered from 01, so it dropped the W00 rows and the totals for that week came out short./n/nExpected: every sale lands in exactly one week, and the first week of the year is never week 00./n/nReported by finance after the January 4 report.","labels":["bug"],"number":1,"title":"Weekly report puts January 1 to 3 in week 00"}],"pageInfo":{"endCursor":"Y3Vyc29yOnYyOpK0MjAyNi0xMS0zMFQxOToxMDoxNVrPAAAAAY-Y_1I=","hasNextPage":false,"hasPreviousPage":false,"startCursor":"Y3Vyc29yOnYyOpK0MjAyNi0xMS0zMFQxOToxMDoxOVrPAAAAAY-ZA64="},"totalCount":3}
```

### 3. `Glob`

```json
{
  "pattern": "{riverbend/**/*.py,sql/*,docs/*}"
}
```

Result:

```
sql/weekly_totals.sql
sql/schema.sql
docs/data-dictionary.md
docs/report-format.md
riverbend/__init__.py
riverbend/report.py
riverbend/load.py
riverbend/__main__.py
```

### 4. `Read`

```json
{
  "file_path": "riverbend-reports/riverbend/report.py"
}
```

Result:

```
1	"""Weekly revenue by store."""
2	import sqlite3
3	from pathlib import Path
4	
5	QUERY = Path(__file__).resolve().parents[1] / "sql" / "weekly_totals.sql"
6	
7	
8	def weekly_totals(conn: sqlite3.Connection) -> list[tuple[str, str, float]]:
9	    """Return (week, store, revenue) rows, newest week first."""
10	    return conn.execute(QUERY.read_text(encoding="utf-8")).fetchall()
11
```

### 5. `Read`

```json
{
  "file_path": "riverbend-reports/sql/weekly_totals.sql"
}
```

Result:

```
1	-- Weekly revenue by store. Rows missing a count or a price are left out, not counted as zero.
2	SELECT
3	    strftime('%Y-W%W', sale_date) AS week,
4	    store,
5	    ROUND(SUM(units * unit_price), 2) AS revenue
6	FROM sales
7	WHERE units IS NOT NULL
8	    AND unit_price IS NOT NULL
9	GROUP BY week, store
10	ORDER BY week DESC, store;
11
```

## The answer

**Issue #1, "Weekly report puts January 1 to 3 in week 00"**, is the one about the weekly report. In the first week of 2027, every store got two rows: `2027-W00` for Friday, January 1 through Sunday, January 3, and `2027-W01` for the rest of the week. Finance's spreadsheet dropped the W00 rows, so that week's totals came out short.

**The file to fix is `sql/weekly_totals.sql`, at line 3:**

```sql
strftime('%Y-W%W', sale_date) AS week,
```

`%W` counts weeks from the first Monday of the year. Any days before that Monday become week `00`, which is what happened to January 1 to 3, 2027. The fix is to use ISO 8601 weeks instead (`%G-W%V`). Those never have a week 00, and each week belongs to exactly one year. `riverbend/report.py` only runs that query, so it doesn't need to change.

Before making the change, three things to note:
- The project's CLAUDE.md says to read `docs/report-format.md` before changing anything the report prints. The week label is part of what finance parses, so the doc should confirm which week scheme it expects.
- SQLite only gained `%G` and `%V` in version 3.46. If the SQLite that ships with your Python is older, the week would have to be worked out another way, for example in Python.
- The project's rules require a test that fails before the fix and passes after it. It would use sales from January 1 to 3, 2027 and check that they land in one week, numbered from 01.

The other open issues: #2 (refunds loading as negative sales) is a loading bug in `riverbend/load.py`, not the report. #3 asks for the gift card payment type to be added to the data dictionary.
