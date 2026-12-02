-- Weekly revenue by store. Rows missing a count or a price are left out, not counted as zero.
SELECT
    strftime('%Y-W%W', sale_date) AS week,
    store,
    ROUND(SUM(units * unit_price), 2) AS revenue
FROM sales
WHERE units IS NOT NULL
    AND unit_price IS NOT NULL
GROUP BY week, store
ORDER BY week DESC, store;
