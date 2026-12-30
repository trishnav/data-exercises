# 09 Left joins

Some of the most useful answers are about things that did not happen: customers with no loan, branches with no sales. Use `LEFT JOIN` to find them. The database is `data/luit/luit.db`.

Open `left_joins.sql` and write one query under each `-- Q` line.

1. Show every application, with its loan if there is one. Columns: `app_id`, `status`, `loan_id`. Applications without a loan must stay in the list.
2. Which applications were approved but never became a loan? Columns: `app_id`, `customer_id`, `applied_on`. Any order.
3. Which loans have no EMI in the `emis` table yet? Columns: `loan_id`, `disbursed_on`. Any order.
4. How many loans did each branch give in October 2026? Columns: `branch_name`, `loans`. All 8 branches must be there, and a branch with none must show 0. Most loans first, then by branch name.
5. Which customers applied but never got any loan? Columns: `customer_id`, `full_name`, `applications` (how many times they applied). Most applications first, then the smaller `customer_id`.
6. The business question: which branches missed their target in October 2026? One lakh is 100,000 rupees. Columns: `branch_name`, `target_lakh`, `lent_lakh` (rounded to 2 decimals, 0 if the branch lent nothing). Show only the branches that lent less than their target. Any order.

## Test it

```bash
pytest sql/09_left_joins
```

Only the first test runs at the start. When it passes, open `test_left_joins.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 6 pass and nothing is skipped.

## Hints

- The table whose rows must all stay goes after `FROM`.
- A missing match shows as NULL. Test it with `IS NULL`, on a column that is never empty in a real match, such as the id.
- If a branch disappears in question 4, look at where you wrote the dates: after `ON` or after `WHERE`?
- `SUM` of no rows is NULL, and NULL is not smaller than anything. `COALESCE(value, 0)` helps in question 6.
