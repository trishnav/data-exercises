# 02 Formulas

The manager of Luit Finance has a meeting in an hour and wants numbers about the loan book. Every number should come from a formula, so you can show how you got it.

Import `data/luit/loans.csv`. Write your formulas on a second sheet, one per question, with a label next to each. `principal` is the amount lent, and `outstanding` is the part that is not paid back yet. Then type the results into `answers.csv`.

1. How much money has been lent in total? Add up `principal`.
2. What is the average principal? Round to the nearest rupee.
3. How many loans have the product `bike`?
4. How many `bike` loans did branch 1 give?
5. How much money did branch 7 lend for the product `phone`?
6. How many loans were disbursed (paid out) on or after 1 January 2026?
7. For how many loans is more than half of the principal still outstanding? Make a new column with `IF` that shows 1 for yes and 0 for no.
8. The manager asks: "What percent of the money we lent as `personal` loans is still outstanding?" Divide the total outstanding by the total principal, for personal loans only. Give a percent with 1 decimal, like 12.3.

## Test it

```bash
pytest spreadsheets/02_formulas
```

Only the first test runs at the start. When it passes, open `test_formulas.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- Question 4 is question 3 with one more pair of range and condition.
- In question 6, put `">="&` in front of the date, and build the date with `DATE(2026,1,1)`.
- In question 8, find the two totals first, each in its own cell. Then divide one cell by the other.
- If you get 0 where you expect a number, check the spelling of the product inside the quotes.
