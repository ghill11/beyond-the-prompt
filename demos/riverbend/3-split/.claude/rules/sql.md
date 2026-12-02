---
paths:
  - "sql/**/*.sql"
---

# SQL conventions

- Keywords in UPPER CASE, identifiers in lower_snake_case.
- One clause per line. Indent column lists and extra conditions by 4 spaces. Commas at the end of a line.
- Name every computed column with AS. Never use SELECT * in a query the report depends on.
- Filter out NULL units and NULL prices before doing arithmetic on them.
- One query per file, named for what it returns, with a plain-language comment above it.
- Every table gets an integer primary key named `<singular>_id`. Dates are stored as ISO 8601 TEXT.
- Use CREATE TABLE IF NOT EXISTS. No database-specific functions, except SQLite's strftime.
