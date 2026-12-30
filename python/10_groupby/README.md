# 10 Grouping and pivoting

It is the monthly review at Luit Finance. Everyone wants the numbers for each product, each branch and each month.

Open `grouping.py` and fill in one function for each question. Delete `pass` when you start on a function.

Every function that returns a table must have the columns in the order given here. The index (the row labels on the left) is not checked, unless the question talks about it. Never change the table you receive.

1. `loans_per_product(loans)`: return the number of loans for each product. Columns: `product`, `loans`. Sorted by `product`.
2. `product_summary(loans)`: columns `product`, `loans` (how many), `total_principal`, `average_principal` (rounded to 2 decimals). Sorted by `product`.
3. `big_cities(customers, minimum)`: return only the cities with at least `minimum` customers. Columns: `city`, `customers`. Most customers first, and when two are equal, by `city` from A to Z.
4. `scores_by_occupation(customers)`: columns `occupation`, `customers` (every row), `with_score` (customers who have a `bureau_score`), `average_score` (rounded to 1 decimal). Sorted by `occupation`.
5. `approval_rates(applications)`: columns `channel`, `applications`, `approved` (how many), `approval_rate` (percent of all applications, rounded to 1 decimal). Best rate first, and when two are equal, by `channel` from A to Z.
6. `add_branch_share(loans)`: return a copy with a new last column `branch_share`: the loan's `principal` as a percent of the total principal of its branch, rounded to 2 decimals. Keep the order of the rows.
7. `branch_by_product(loans)`: return a pivot table of total `principal`, with one row for each `branch_id` (as the index), one column for each `product`, and 0 where a branch has no such loan.
8. `weak_months(emis, target)`: in which months did collection go badly? Return one row for each `due_date` with the columns `due_date`, `due` (total `amount_due`), `collected` (total `amount_paid`) and `collection_rate` (percent, rounded to 1 decimal). Keep only the dates where the rounded rate is below `target`. Sorted by `due_date`.

## Test it

```bash
pytest python/10_groupby
```

Only the first test runs at the start. When it passes, open `test_grouping.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- `groupby` already sorts by the group, so you only need `sort_values` when another order is asked for.
- `size` and `count` are different when values are missing.
- There is no `HAVING`. Make the table first, then filter it.
- In question 6 the answer has as many rows as the input. Which method gives one value for each row?
