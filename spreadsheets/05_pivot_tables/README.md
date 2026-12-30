# 05 Pivot tables

The operations team of Luit Finance wants to know where loan applications come from and what happens to them. Answer with pivot tables, not with formulas.

Import `applications.csv` and `loans.csv` from `data/luit/`. Questions 1 to 3 and 6 use the applications, questions 4 and 5 use the loans. Type the results into `answers.csv`.

1. How many applications have the status `rejected`?
2. How many applications came through the `app` channel and have the status `dropped`? Dropped means that the customer gave up.
3. What percent of all applications from the `app` channel were dropped? Give 1 decimal, like 12.3.
4. In which month did Luit Finance lend the most money? Add up `principal` by the month of `disbursed_on`. Type the month as year and month number with a dash, like 2026-04.
5. Which branch has the highest **average** principal for `personal` loans? Type the `branch_id`.
6. The team wants to know where to look first. Take each pair of `channel` and `product`, for example `app` with `phone`. What is the rejection rate of the pair with the highest one? The rejection rate is the percent of the pair's applications with the status `rejected`. Give 1 decimal.

## Test it

```bash
pytest spreadsheets/05_pivot_tables
```

Only the first test runs at the start. When it passes, open `test_pivot_tables.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 6 pass and nothing is skipped.

## Hints

- To count applications, put `app_id` in Values and check that it says count, not sum.
- For questions 3 and 6, show the values as a percent of the row total.
- For question 5, filter the pivot table by product and change how the values are summarised.
- For question 6, you can put two fields in Rows, one under the other.
