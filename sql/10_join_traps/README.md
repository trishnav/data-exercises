# 10 Join traps

A join can repeat rows without any warning, and then every sum is too big. In this exercise you find the wrong number, then get the right one. The database is `data/luit/luit.db`.

Open `join_traps.sql` and write one query under each `-- Q` line.

1. Join `loans` to `emis`. In one row, show the number of rows as `joined_rows` and the number of different loans as `different_loans`.
2. Show one row for each loan that has EMIs. Columns: `loan_id`, `principal`, `received` (the total `amount_paid`). Any order.
3. What is the total principal of the loans that have at least one EMI? Return one number, called `total_principal`. Each loan must count once.
4. For each customer with 3 or more applications, count the applications and the loans. Columns: `customer_id`, `applications`, `loans` (0 if none). Any order. Join on `customer_id`, and count carefully.
5. The business question: how much has each branch lent, and how much has come back in EMIs? Columns: `branch_name`, `lent`, `received`. Include every loan, also the ones that have no EMI yet. Biggest `lent` first.

## Test it

```bash
pytest sql/10_join_traps
```

Only the first test runs at the start. When it passes, open `test_join_traps.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 5 pass and nothing is skipped.

## Hints

- Before you add anything up, ask: what does one row stand for now?
- `COUNT(DISTINCT column)` counts each value once, however often it is repeated.
- For question 3, do you need any column from `emis`? If not, you may not need the join.
- For question 5, first write a query that gives one row per loan from `emis`. Then put it in brackets and join to it.
