# 04 New Columns, CASE and NULL

The tables hold the facts, but the managers ask for things that are not stored: how much is paid back, who is a risk, who has no credit score. The database is `data/luit/luit.db`.

Open `case_and_null.sql` and write one query under each `-- Q` line. Put the columns in the order the question gives them.

1. The new Itanagar branch wants its first report. For each loan at branch 8, show the `loan_id`, `principal`, `outstanding` and a new column `repaid`, which is the principal minus the outstanding amount.
2. The Tezpur manager prefers percentages. For each loan at branch 4, show the `loan_id` and `repaid_percent`: the repaid amount as a percent of the principal, rounded to 1 decimal place.
3. A customer without a credit score needs a visit before we lend. Show the `customer_id`, `full_name` and `occupation` of every customer whose `bureau_score` is missing.
4. Empty cells confuse people who read a printed list. For each application at branch 8, show the `app_id`, `status` and a column `decision`: the `decided_on` date, or the text `no decision` when the date is missing.
5. The credit team works with bands, not scores. For each customer who lives in Tezpur, show the `customer_id`, `bureau_score` and a column `band`: `strong` for 750 or more, `fair` for 650 to 749, `weak` for less than 650, and `no score` when the score is missing.
6. A new fast loan is only for customers with a score of 700 or more. Count the customers who can't get it: the score is below 700, or there is no score. Call the column `not_ready`.
7. The collections team wants its call list for the EMIs due on 2026-11-05 that are not paid (`paid_on` is missing). Show the `emi_id`, `loan_id`, `amount_due`, a column `late_fee` (2 percent of the amount due, rounded to 2 decimal places) and a column `action`: `call` when the amount due is 5,000 or more, `message` for the rest. Largest amount due first, and the lower `emi_id` first when two are equal.

## Test it

```bash
pytest sql/04_case_and_null
```

Only the first test runs at the start. When it passes, open `test_case_and_null.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- If a percent comes out as 0 or 100 on nearly every row, look again at integer division in the lesson.
- `= NULL` never finds anything. There is a special way to ask for missing values.
- `CASE` stops at the first `WHEN` that is true, so the order of the lines matters.
