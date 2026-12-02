# CLAUDE.md

## About this project

Riverbend Reports turns the daily sales exports from Riverbend Coffee's three stores (Main St, Campus and Riverside) into a weekly revenue report. It loads each CSV export into SQLite and runs the report query in `sql/`. The finance team reads the report every Monday morning, and their spreadsheet parses it, so the output format matters.

## About me

- I'm usually the only developer on this project, so keep explanations short.
- I use VS Code on a Mac, with the Python extension.
- Don't apologize. Just fix it.
- When you're not sure, ask instead of guessing.
- I like small commits with clear messages.
- Use American spelling.
- Show me the diff before you make a big change.

## Setup

1. Install Python 3.9 or later.
2. Create a virtual environment: `python -m venv .venv`
3. Activate it: `source .venv/bin/activate` (on Windows: `.venv\Scripts\activate`)
4. Install the dependencies: `pip install -r requirements.txt`
5. Run the tests to make sure everything works: `python -m unittest`
6. Run the report on the sample data: `python -m riverbend data/sales.csv`

## Folder layout

```
riverbend/            the Python package
  __init__.py         version number
  __main__.py         command-line entry point
  load.py             loads a CSV export into SQLite
  report.py           runs the weekly totals query
sql/
  schema.sql          table definition
  weekly_totals.sql   the weekly revenue query
tests/
  test_report.py      unit tests
data/
  sales.csv           sample export (ten days, three stores)
docs/
  data-dictionary.md  what each column means
  report-format.md    the output format finance depends on
CHANGELOG.md          what changed in each version
```

## How the code works

1. `python -m riverbend <export.csv>` runs `riverbend/__main__.py`.
2. `__main__.py` checks that it got exactly one argument. If not, it prints the usage line and exits.
3. It calls `connect()` in `load.py` with no arguments, which opens an in-memory SQLite database.
4. `connect()` reads `sql/schema.sql` and runs it with `executescript()`, so the `sales` table exists.
5. `__main__.py` then calls `load_sales(conn, path)`.
6. `load_sales()` opens the CSV with `newline=""` and `encoding="utf-8"`, and reads it with `csv.DictReader`.
7. For each row, it keeps date, store, product, category, units, unit_price and payment.
8. `units` goes through `_number(text, int)` and `unit_price` through `_number(text, float)`.
9. `_number()` returns None when the conversion raises ValueError, so blanks and "n/a" become NULL.
10. All the rows are inserted in one `executemany()` call with `?` parameters, then committed.
11. `load_sales()` returns the number of rows it read.
12. `__main__.py` prints "Loaded <n> sales."
13. It calls `weekly_totals(conn)` in `report.py`.
14. `weekly_totals()` reads `sql/weekly_totals.sql` and runs it.
15. The query groups by week (`strftime('%Y-W%W', sale_date)`) and store, sums units times unit_price, and rounds to cents.
16. It skips rows where units or unit_price is NULL.
17. Results come back newest week first, then by store name.
18. `__main__.py` prints one line per row in the report format below.
19. The database is in memory, so nothing is saved when the program ends.

## Python style

- Follow PEP 8.
- Indent with 4 spaces, never tabs.
- Keep lines under 100 characters.
- Put type hints on every public function.
- Use f-strings, not % formatting or .format().
- Use pathlib for file paths, not os.path.
- Open every file with an explicit encoding="utf-8".
- Name functions and variables in snake_case, classes in PascalCase, and constants in UPPER_CASE.
- Start every module with a one-line docstring saying what it's for.
- Give every public function a docstring. Keep it to one or two lines unless the behavior is surprising.
- Prefer small functions. If a function needs comments to explain its sections, split it.
- Don't catch bare exceptions. Catch the specific error you expect.
- Use the standard library. Don't add a dependency without asking me first.
- Use the csv module for CSV files. Never split lines on commas.
- Use sqlite3 parameters (?) for every value in a query. Never build SQL with f-strings.
- Functions return data. Only `__main__.py` prints.
- Keep imports at the top of the file: standard library first, then local modules.
- Don't leave commented-out code behind.
- No global variables except module-level constants.
- Dates are ISO 8601 strings (YYYY-MM-DD) everywhere in the code.
- Money is a float, but always round it to cents with round(x, 2) before showing or comparing it.

## SQL style

- Write SQL keywords in UPPER CASE and identifiers in lower_snake_case.
- Put each clause on its own line: SELECT, FROM, WHERE, GROUP BY, ORDER BY.
- Indent column lists and extra WHERE conditions by 4 spaces.
- Put commas at the end of a line, not the start.
- Name every computed column with AS.
- Give every table an integer primary key named <singular>_id.
- Store dates as TEXT in ISO 8601 format.
- Never use SELECT * in a query the report depends on.
- Filter out NULL units and NULL prices before doing arithmetic on them.
- Keep each query in its own file in sql/, named for what it returns.
- Put a comment above every query saying what it returns, in words a non-developer could follow.
- Use CREATE TABLE IF NOT EXISTS, so the schema can be applied more than once.
- Don't use database-specific functions, except SQLite's strftime.

## Testing

- Tests live in tests/ and use unittest. Don't add pytest.
- Name test files test_<module>.py and test classes <Thing>Test.
- Run the whole suite with `python -m unittest` from the project root.
- Run one file with `python -m unittest tests.test_report`.
- Every bug fix gets a test that fails before the fix and passes after it.
- Tests use the sample data in data/sales.csv. Don't change that file. If you need different data, build it inside the test.
- Use an in-memory database (connect() with no arguments) in tests. Never write a database file during a test.
- Tests must not depend on each other or on the order they run in.
- Keep each test focused on one behavior, and name it for that behavior.
- If a test takes more than a second, say so in its docstring.
- Run the tests before every commit.

## Data dictionary

The `sales` table holds one row per line on a receipt.

| Column | Type | Meaning |
| --- | --- | --- |
| sale_id | INTEGER | Primary key, assigned by SQLite |
| sale_date | TEXT | The date of the sale, as YYYY-MM-DD |
| store | TEXT | Main St, Campus or Riverside |
| product | TEXT | The menu item, such as Latte or Muffin |
| category | TEXT | drink or food |
| units | INTEGER | How many were sold. NULL when the register didn't record a count. |
| unit_price | REAL | Price per unit, in dollars. NULL when the price is missing from the receipt. |
| payment | TEXT | card, cash or app |

- The CSV export also has loyalty_member and notes columns. They aren't loaded.
- Revenue is units times unit_price. A row with a NULL in either is left out of revenue, not counted as zero.
- A week runs Monday to Sunday and is labeled YYYY-Www, using SQLite's %W week number.
- Store names must match exactly, including capitalization.

## Report format

Finance's spreadsheet reads the output by position. Don't change it without a MAJOR version bump.

- Line 1 is "Loaded <n> sales."
- Then one line per week and store: the week, two spaces, the store padded to 10 characters, one space, then revenue right-aligned in 8 characters with 2 decimals.
- Newest week first. Within a week, stores in alphabetical order.
- A store with no countable sales in a week doesn't get a line.

Example output, from the sample data:

```
Loaded 30 sales.
2026-W40  Campus        39.25
2026-W40  Main St       43.95
2026-W40  Riverside     38.95
2026-W39  Campus        30.00
2026-W39  Main St       37.75
2026-W39  Riverside     27.65
```

## Releasing a new version

1. Pick the new version number. We use semantic versioning, MAJOR.MINOR.PATCH:
   - PATCH for bug fixes that don't change the report's output.
   - MINOR for new reports or new information that doesn't change existing lines.
   - MAJOR for anything that changes existing output, because finance's spreadsheet reads it.
2. Update __version__ in riverbend/__init__.py.
3. Add an entry at the top of CHANGELOG.md, with the version, the date and a short list of changes.
4. Commit with the message "Release x.y.z".
5. Tag it: `git tag vx.y.z`
6. Push the commit and the tag: `git push && git push --tags`
7. Deploy (see below).

## Deploying the weekly report job

The report runs every Monday at 6:00 a.m. on the reports server, reports.riverbend.example, as the reports user.

1. Make sure you're on main and up to date: `git checkout main && git pull`
2. Run the tests: `python -m unittest`. Don't deploy if anything fails.
3. Check that __version__ in riverbend/__init__.py matches the release you're deploying.
4. Back up the current version on the server:
   `ssh reports@reports.riverbend.example "rm -rf /opt/riverbend-previous && cp -r /opt/riverbend /opt/riverbend-previous"`
5. Copy the package and the SQL to the server:
   `scp -r riverbend sql reports@reports.riverbend.example:/opt/riverbend/`
6. Log in: `ssh reports@reports.riverbend.example`
7. Run the report once by hand against last week's export:
   `cd /opt/riverbend && python3 -m riverbend /srv/exports/latest.csv`
8. Check that the output has a line for every store in every week. If a store is missing, stop and check the export.
9. Check that the cron entry is still there. `crontab -l` should show:
   `0 6 * * 1 cd /opt/riverbend && python3 -m riverbend /srv/exports/latest.csv > /srv/reports/weekly.txt`
10. Log out, and post in #finance-reports that the new version is live, with its version number.

If a deploy goes wrong:

- Copy /opt/riverbend-previous/ back over /opt/riverbend/.
- Run step 7 again to confirm the old version works.
- Tell finance the Monday report may be late.

Never deploy between 5:45 and 6:15 a.m. on a Monday.

## Git

- Commit messages: a short summary line in the imperative ("Add weekly totals query"), under 60 characters.
- One logical change per commit.
- Never commit data files other than data/sales.csv.
- Never commit a database file (*.db or *.sqlite).
- Work on main. This project doesn't use feature branches.

## Troubleshooting notes

- 2026-03-02: The Monday report listed Campus twice. The export had "Campus " with a trailing space. Fixed by cleaning the export by hand.
- 2026-04-13: Riverside's revenue was zero for a week. A register update put "n/a" in every unit_price. Fixed upstream.
- 2026-05-18: cron didn't run because the server's clock was on UTC. Moved the cron time.
- 2026-06-08: sqlite3 raised "database is locked" when two people ran the report on the server at once. Don't run it by hand while cron is running.
- 2026-07-20: A test failed on Windows because a file was opened without encoding="utf-8". Always pass the encoding.
- 2026-08-31: strftime('%W') puts January 1-3 in week 00 in some years. Finance is fine with that.
- 2026-09-14: Someone added pandas to speed up the report. Removed it, because the data is tiny.

## Important reminders

- ALWAYS run the tests before you say you're done.
- NEVER change data/sales.csv.
- NEVER use SELECT *.
- ALWAYS round money to cents.
- ALWAYS ask before adding a dependency.
- Use the csv module. NEVER split on commas.
- Keep answers short.
