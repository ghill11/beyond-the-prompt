---
paths:
  - "riverbend/**/*.py"
  - "tests/**/*.py"
---

# Python conventions

- PEP 8, 4-space indents, and lines under 100 characters.
- Type hints and a one- or two-line docstring on every public function. A one-line docstring at the top of every module.
- f-strings for formatting, pathlib for paths, and `encoding="utf-8"` on every `open()`.
- Catch the specific exception you expect, never a bare `except`.
- Read CSV files with the csv module. Never split on commas.
- Pass every value to SQLite as a `?` parameter. Never build SQL with f-strings.
- Functions return data. Only `__main__.py` prints.
- Dates are ISO 8601 strings (YYYY-MM-DD). Round money to cents with `round(x, 2)` before showing or comparing it.
- No commented-out code, and no global variables except module-level constants.

## Tests

- `unittest` only, in `tests/`. Name files `test_<module>.py` and classes `<Thing>Test`.
- Every bug fix gets a test that fails before the fix and passes after it.
- Use an in-memory database (`connect()` with no arguments). Never write a database file in a test.
- Each test checks one behavior, is named for it, and doesn't depend on any other test.
