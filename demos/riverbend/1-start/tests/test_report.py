"""Tests for loading the sample export and the weekly totals."""
import unittest
from pathlib import Path

from riverbend.load import connect, load_sales
from riverbend.report import weekly_totals

SAMPLE = Path(__file__).resolve().parents[1] / "data" / "sales.csv"


class WeeklyTotalsTest(unittest.TestCase):
    def setUp(self):
        self.conn = connect()
        self.loaded = load_sales(self.conn, SAMPLE)

    def test_loads_every_row(self):
        self.assertEqual(self.loaded, 30)

    def test_missing_numbers_become_null(self):
        nulls = self.conn.execute(
            "SELECT COUNT(*) FROM sales WHERE units IS NULL OR unit_price IS NULL"
        ).fetchone()[0]
        self.assertEqual(nulls, 3)

    def test_every_store_reported_each_week(self):
        weeks = {}
        for week, store, _ in weekly_totals(self.conn):
            weeks.setdefault(week, set()).add(store)
        for stores in weeks.values():
            self.assertEqual(stores, {"Main St", "Campus", "Riverside"})

    def test_revenue_is_rounded_to_cents(self):
        for _, _, revenue in weekly_totals(self.conn):
            self.assertEqual(revenue, round(revenue, 2))


if __name__ == "__main__":
    unittest.main()
