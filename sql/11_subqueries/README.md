# 11 Subqueries

Some questions need an answer before you can ask them. "Which loans are above average?" needs the average first. Put one query inside another. The database is `data/luit/luit.db`.

Open `subqueries.sql` and write one query under each `-- Q` line.

1. Which loans are bigger than the average loan? Columns: `loan_id`, `principal`. Any order. Do not type the average yourself.
2. Which customers have a loan from the Itanagar branch? Columns: `customer_id`, `full_name`. Use `IN` with a subquery, not a join to `loans`. You may type the branch id, which is 8. Any order.
3. How many customers never got a loan? Return one number, called `customers`. Use `NOT IN`.
4. On average, how many loans does one borrower have? Count the loans of each customer first, then take the average of those counts. Return one number, called `avg_loans`, rounded to 2 decimals.
5. Compare each branch with the whole company. Columns: `branch_name`, `avg_loan`, `difference` (branch average minus company average). Round both numbers to 0 decimals, only at the end. Any order.
6. The business question: what is the biggest loan each branch ever gave? Columns: `branch_id`, `loan_id`, `principal`. Any order. Use a subquery that looks at the branch of the outer row.

## Test it

```bash
pytest sql/11_subqueries
```

Only the first test runs at the start. When it passes, open `test_subqueries.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 6 pass and nothing is skipped.

## Hints

- Write the inner query alone and run it first. When it is right, put brackets around it.
- After `=` or `>` the inner query must give one value. After `IN` it may give a whole column.
- A subquery after `FROM` is a small table. Give it a name.
- In question 6, you use `loans` twice, so each copy needs its own short name.
