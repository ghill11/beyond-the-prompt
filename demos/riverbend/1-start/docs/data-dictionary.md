# Data dictionary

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

## Notes

- The CSV export also has `loyalty_member` and `notes` columns. They aren't loaded.
- Revenue is units times unit_price. A row with a NULL in either is left out of revenue, not counted as zero.
- A week runs Monday to Sunday and is labeled YYYY-Www, using SQLite's `%W` week number.
- Store names must match exactly, including capitalization.
