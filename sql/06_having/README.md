# 06 HAVING and Conditional Counts

The managers now want only the groups that need attention, and several counts side by side in one table. The database is `data/luit/luit.db`.

Open `having.sql` and write one query under each `-- Q` line. Put the columns in the order the question gives them.

1. The company may open small offices in its largest cities. Show each `city` with more than 100 customers, and the number in a column called `customers`.
2. A customer who keeps coming back may need a better loan. Show the `customer_id` of every customer with four or more applications, and the number in a column called `applications`.
3. The owner watches large personal loans closely. Look only at personal loans with a `disbursed_on` date in 2026. Show each `branch_id` whose average principal is above 85,000, with the average rounded to a whole number in a column called `avg_principal`.
4. The head office wants one line for each branch. Show the `branch_id` and three counts of applications: `approved`, `rejected` and `dropped`. Sort by `branch_id`.
5. Do app customers get a loan as often as people who walk into a branch? For each `channel`, show the number of applications (`applications`) and `approval_rate`: approved applications as a percent of all applications, rounded to 1 decimal place. Highest rate first.
6. The collections manager wants the loans that are in real trouble. Use the `emis` table. For each `loan_id` with three or more unpaid EMIs (`paid_on` is missing), show the number of unpaid EMIs (`unpaid`) and the total `amount_due` of those EMIs (`overdue`). Largest `overdue` first, and the lower `loan_id` first when two are equal.
7. The owner believes that a branch with a high rejection rate needs training. Count only applications with a decision (approved or rejected) and applied for in 2026. Show the `branch_id`, the number of decided applications (`decided`) and `rejection_rate` (rejected as a percent of decided, rounded to 1 decimal place). Keep only branches with at least 50 decided applications and a rejection rate above 27 percent. Highest rate first.

## Test it

```bash
pytest sql/06_having
```

Only the first test runs at the start. When it passes, open `test_having.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `WHERE` removes rows before they are grouped. `HAVING` removes groups afterwards.
- Ask yourself: is this rule about one row, or about a whole group?
- A `CASE` that gives 1 or 0 for each row becomes a count when you put it inside `SUM`.
- You can join two rules in `HAVING` with `AND`, just as in `WHERE`.
