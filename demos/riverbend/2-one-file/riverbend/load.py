"""Load a daily sales export (CSV) into SQLite."""
import csv
import sqlite3
from pathlib import Path

SCHEMA = Path(__file__).resolve().parents[1] / "sql" / "schema.sql"


def connect(db_path: str = ":memory:") -> sqlite3.Connection:
    """Open a database and make sure the tables exist."""
    conn = sqlite3.connect(db_path)
    conn.executescript(SCHEMA.read_text(encoding="utf-8"))
    return conn


def load_sales(conn: sqlite3.Connection, csv_path: str | Path) -> int:
    """Insert every row of a sales export. Blank or unreadable numbers become NULL."""
    with open(csv_path, newline="", encoding="utf-8") as f:
        rows = [
            (r["date"], r["store"], r["product"], r["category"],
             _number(r["units"], int), _number(r["unit_price"], float), r["payment"])
            for r in csv.DictReader(f)
        ]
    conn.executemany(
        "INSERT INTO sales (sale_date, store, product, category, units, unit_price, payment) "
        "VALUES (?, ?, ?, ?, ?, ?, ?)",
        rows,
    )
    conn.commit()
    return len(rows)


def _number(text: str, kind: type) -> int | float | None:
    try:
        return kind(text)
    except ValueError:
        return None
