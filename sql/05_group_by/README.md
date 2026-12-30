# 05 Aggregates and GROUP BY

It is the end of the month. The managers at Luit Finance want totals, not lists. The database is `data/luit/luit.db`.

Open `group_by.sql` and write one query under each `-- Q` line. Put the columns in the order the question gives them.

1. The owner asks one question: how much money have we lent so far? Add up the `principal` of all loans. Call the column `total_lent`.
2. The marketing team wants to know where applications come from. Show each `channel` and the number of applications in a column called `applications`.
3. The product team is planning a new loan. Show each `occupation` and the average monthly income, rounded to a whole number, in a column called `avg_income`. Highest average first.
4. The credit team wants to know where scores are missing. For each `state`, show the number of customers (`customers`), the number who have a bureau score (`with_score`) and the number who don't (`without_score`).
5. A trainer wants real numbers for new staff. For each `product` in the `loans` table, show the number of loans (`loans`), the smallest principal (`smallest`), the largest principal (`largest`) and the average `annual_rate` rounded to 2 decimal places (`avg_rate`).
6. The branch managers compare what they sell. For each pair of `branch_id` and `product`, show the number of loans (`loans`) and the total principal (`lent`). Sort by `branch_id`, and inside each branch show the largest total first.
7. The owner wants to know how much of the money we lent has not come back. For each `branch_id`, show the total `principal` (`lent`), the total `outstanding` (`still_out`) and `still_out_percent`: still out as a percent of lent, rounded to 1 decimal place. Highest percent first.

## Test it

```bash
pytest sql/05_group_by
```

Only the first test runs at the start. When it passes, open `test_group_by.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- Every column in your `SELECT` is either in the `GROUP BY` or inside a function such as `SUM`.
- `COUNT(*)` counts rows. `COUNT(column)` skips the rows where that column is NULL.
- For question 7, divide one total by the other total. Don't average the percent of each loan.
