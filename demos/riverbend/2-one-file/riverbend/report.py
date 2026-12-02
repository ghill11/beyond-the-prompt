"""Weekly revenue by store."""
import sqlite3
from pathlib import Path

QUERY = Path(__file__).resolve().parents[1] / "sql" / "weekly_totals.sql"


def weekly_totals(conn: sqlite3.Connection) -> list[tuple[str, str, float]]:
    """Return (week, store, revenue) rows, newest week first."""
    return conn.execute(QUERY.read_text(encoding="utf-8")).fetchall()
