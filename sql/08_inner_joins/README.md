# 08 Inner joins

The `loans` table knows only a `branch_id` and a `customer_id`. The names live in other tables. Join the tables, so that a person can read your answers. The database is `data/luit/luit.db`.

Open `inner_joins.sql` and write one query under each `-- Q` line.

1. Show every loan with the name of its branch. Columns: `loan_id`, `principal`, `branch_name`.
2. Who took a loan of 145,000 or more? Columns: `full_name`, `city`, `principal`. Largest loan first. If two loans are equal, the smaller `loan_id` comes first.
3. For each branch, count the loans and add up the money lent. Columns: `branch_name`, `loans`, `total_lent`. Biggest total first.
4. For each customer occupation, count the loans and find the average loan. Columns: `occupation`, `loans`, `avg_loan` (rounded to 0 decimals). Any order.
5. Three tables this time. Show the loans given to farmers in November 2026. Columns: `full_name`, `branch_name`, `product`, `principal`. Any order.
6. The business question: through which channel do customers wait longest for their money? For each application `channel`, find the average number of days from `applied_on` to `disbursed_on`. Columns: `channel`, `loans`, `avg_days` (rounded to 1 decimal). Slowest channel first.

## Test it

```bash
pytest sql/08_inner_joins
```

Only the first test runs at the start. When it passes, open `test_inner_joins.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 6 pass and nothing is skipped.

## Hints

- Write `FROM` and `JOIN ... ON` first. Add the columns to `SELECT` after that.
- If the database says a column is ambiguous, two tables have a column with that name. Put the table's short name in front of it.
- For question 5, add one more `JOIN` line under the first one.
- For question 6, both tables have an `app_id`. `julianday()` turns a date into a number, so you can subtract.
