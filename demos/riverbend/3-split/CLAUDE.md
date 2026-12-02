# Riverbend Reports

Turns the daily sales exports from Riverbend Coffee's three stores into a weekly revenue report. The finance team's spreadsheet parses that report every Monday, so its output format is a contract.

Setup and commands:

@README.md

## Every task

- Standard library only. Ask before adding a dependency.
- Run `python -m unittest` before you say you're done.
- Never change `data/sales.csv`. Build any other test data inside the test.
- Commit messages: an imperative summary under 60 characters, one logical change per commit.

## When it applies

- Before changing a table, a column, or how a column is loaded, read `docs/data-dictionary.md`.
- Before changing anything the report prints, read `docs/report-format.md`.
- To release or deploy, use the `release` skill.
- Python and SQL conventions load on their own when you work on those files (`.claude/rules/`).
