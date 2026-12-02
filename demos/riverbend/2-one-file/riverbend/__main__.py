"""Print weekly revenue by store: python -m riverbend <export.csv>"""
import sys

from riverbend.load import connect, load_sales
from riverbend.report import weekly_totals

if len(sys.argv) != 2:
    sys.exit("usage: python -m riverbend <export.csv>")

conn = connect()
count = load_sales(conn, sys.argv[1])
print(f"Loaded {count} sales.")
for week, store, revenue in weekly_totals(conn):
    print(f"{week}  {store:<10} {revenue:>8.2f}")
