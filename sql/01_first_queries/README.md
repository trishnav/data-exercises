# 01 First queries

Write your first SQL. The database is `data/luit/luit.db`, the books of Luit Finance, a small (invented) lender in the North East with 8 branches.

Open `first_queries.sql` and write one query under each `-- Q` line.

1. Show every column and every row of the `branches` table.
2. Show the name and the state of each branch, in that order.
3. Show the name, city and monthly income of every customer.
4. Count the customers. Call the column `customers`.

## Test it

```bash
pytest sql/01_first_queries
```

Only the first test runs at the start. When it passes, open `test_first_queries.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 4 pass and nothing is skipped.

## Hints

- `*` means "every column".
- `COUNT(*)` counts rows, and `AS` gives a column its name.
