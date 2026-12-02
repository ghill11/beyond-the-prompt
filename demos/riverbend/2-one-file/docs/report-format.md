# Report format

Finance's spreadsheet reads the report's output by position, so the format is a contract. Change it only in a MAJOR release, and tell finance first.

    Loaded 30 sales.
    2026-W40  Campus        39.25
    2026-W40  Main St       43.95

- Line 1 is `Loaded <n> sales.`
- Then there's one line per week and store: the week (`YYYY-Www`), two spaces, the store name padded to 10 characters, one space, then revenue right-aligned in 8 characters with 2 decimals.
- The newest week comes first. Within a week, stores are in alphabetical order.
- A store with no countable sales in a week doesn't get a line.
