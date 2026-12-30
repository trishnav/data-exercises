# 12 CTEs

The manager asks longer questions now. Answer them in small named steps with `WITH`, and check each step before you write the next. The database is `data/luit/luit.db`.

Open `ctes.sql` and write one query under each `-- Q` line.

1. First step: total lent per `branch_id`. Then show the branches that lent more than 1 crore (10,000,000) in total. Columns: `branch_name`, `total_lent`. Any order.
2. How many customers have 1 loan, how many have 2, and so on? Columns: `loans`, `customers`. Smallest number of loans first.
3. For each channel, how many applications came in, how many became loans, and what percent is that? Columns: `channel`, `applications`, `loans`, `loan_pct` (rounded to 1 decimal). Highest percent first.
4. A customer who does not pay even the first EMI is a warning sign. For this question, "missed" means the EMI with `emi_no` 1 has no `paid_on` date. Columns: `branch_name`, `first_emis` (loans with a first EMI), `missed`, `missed_pct` (rounded to 1 decimal). Include branches with 0 missed if they have first EMIs. Any order.
5. The business question: which customers have 2 or more loans and also have unpaid EMIs? An EMI is unpaid if it has no `paid_on` date. Columns: `customer_id`, `full_name`, `loans`, `unpaid_amount` (total `amount_due` of the unpaid EMIs). Biggest `unpaid_amount` first, then the smaller `customer_id`.

## Test it

```bash
pytest sql/12_ctes
```

Only the first test runs at the start. When it passes, open `test_ctes.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 5 pass and nothing is skipped.

## Hints

- Say the question aloud and listen for the steps. Each "first find" is a CTE.
- To check a step, end the query with `SELECT * FROM step_name` and run it.
- `WITH` is written once. A comma goes between two CTEs, and no comma goes after the last one.
- Whole number divided by whole number loses the decimals in SQLite. Start with `100.0 *`.
