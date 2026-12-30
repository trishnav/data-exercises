# 14 Running totals and change

How much have we lent so far this year? Is this month better than the last one? Answer with `SUM() OVER` and `LAG`. The database is `data/luit/luit.db`.

Open `window_totals.sql` and write one query under each `-- Q` line.

1. Take the loans of November 2026 in order of `disbursed_on`, then `loan_id`. Show the money lent so far after each loan. Columns: `loan_id`, `disbursed_on`, `principal`, `running_total`. Keep that same order.
2. What share of all the money lent comes from each branch? Columns: `branch_name`, `total_lent`, `share_pct` (rounded to 1 decimal). Biggest share first.
3. For each month of 2026, show the money lent in that month and the money lent so far in the year. Columns: `month` (like 2026-01), `total_lent`, `year_so_far`. In month order.
4. For every month in the books, compare the money lent with the month before. Columns: `month`, `total_lent`, `change` (in rupees), `change_pct` (rounded to 1 decimal). The first month has no month before it, so its change is NULL. In month order.
5. One busy month can fool you. For every month in the books, show the average of that month and the two months before it. Columns: `month`, `total_lent`, `avg_3_months` (rounded to 0 decimals). In month order. The first two months average the months they have.
6. The business question: in which month of 2026 did each branch pass 50 lakh (5,000,000) lent in the year? "Pass" means the running total is 5,000,000 or more for the first time. Columns: `branch_name`, `month`, `year_so_far` (the running total in that month). Leave out branches that never got there. Earliest month first, then branch name.

## Test it

```bash
pytest sql/14_window_totals
```

Only the first test runs at the start. When it passes, open `test_window_totals.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 6 pass and nothing is skipped.

## Hints

- From question 2 on, make one row per month or per branch in a CTE first. Then use the window function on that small table.
- `OVER ()` with nothing inside means all the rows.
- `LAG(column) OVER (ORDER BY ...)` brings the value from the row before.
- In question 6, build three steps: total per month, running total, then keep the first month that is big enough.
