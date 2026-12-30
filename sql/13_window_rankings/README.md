# 13 Window rankings

Who is first, who is second, and who is first in each group? Number the rows with window functions. The database is `data/luit/luit.db`.

Open `window_rankings.sql` and write one query under each `-- Q` line.

1. Number the loans from biggest to smallest, and show the first 10. Columns: `loan_id`, `principal`, `row_num`. If two loans are equal, the smaller `loan_id` gets the smaller number. Sort by `row_num`.
2. Rank the branches by monthly target, highest first. Columns: `branch_name`, `monthly_target_lakh`, `rnk` (from `RANK`), `dense_rnk` (from `DENSE_RANK`). Any order. Look at what happens after a tie.
3. Take the loans of November 2026. Rank each one inside its own branch, biggest first, with `RANK`. Columns: `branch_id`, `loan_id`, `principal`, `rnk`. Any order.
4. Show the second loan of every customer who came back for one. Number each customer's loans by `disbursed_on`, then by `loan_id`. Columns: `customer_id`, `loan_id`, `disbursed_on`. Any order.
5. In which month did each branch lend the most? Columns: `branch_name`, `month` (like 2026-10), `total_lent`. One row per branch, sorted by branch name.
6. The business question: the manager wants to call the biggest customers of each branch. Show the 3 biggest loans of 2026 in each branch. If two loans are equal, the smaller `loan_id` comes first. Columns: `branch_name`, `place` (1, 2 or 3), `full_name`, `principal`. Sort by branch name, then `place`.

## Test it

```bash
pytest sql/13_window_rankings
```

Only the first test runs at the start. When it passes, open `test_window_rankings.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 6 pass and nothing is skipped.

## Hints

- The word after "each" usually goes into `PARTITION BY`.
- You can't use a rank in the `WHERE` of the same query. Make the rank in a CTE, then filter in the next step.
- `ROW_NUMBER` never gives the same number twice, so tell it how to break a tie.
- In question 5, get one row per branch and month first. Rank after that.
