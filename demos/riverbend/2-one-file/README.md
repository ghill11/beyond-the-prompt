# Riverbend Reports

Weekly revenue by store, from Riverbend Coffee's daily sales exports. Riverbend Coffee is fictional, and so is its data.

## Requirements

Python 3.11 or later. No other packages.

## Run the report

    python -m riverbend data/sales.csv

## Run the tests

    python -m unittest

Run one test file with `python -m unittest tests.test_report`.

## Files

- `riverbend/`: the code
- `sql/`: the table definition and the report query
- `tests/`: unit tests, which use the sample export in `data/sales.csv`
- `docs/`: the data dictionary and the report format
- `CHANGELOG.md`: what changed in each version
