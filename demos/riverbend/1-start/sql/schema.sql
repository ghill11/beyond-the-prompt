-- One row per line on a receipt. See docs/data-dictionary.md.
CREATE TABLE IF NOT EXISTS sales (
    sale_id INTEGER PRIMARY KEY,
    sale_date TEXT NOT NULL,
    store TEXT NOT NULL,
    product TEXT NOT NULL,
    category TEXT NOT NULL,
    units INTEGER,
    unit_price REAL,
    payment TEXT NOT NULL
);
