# 03 Functions

Luit Finance keeps doing the same sums by hand. You will turn them into functions that anyone in the office can use.

Write the bodies in `loans.py`.

1. `share(part, whole)`: return `part` as a percentage of `whole`, rounded to 1 decimal. `share(370, 655)` gives `56.5`. If `whole` is 0, return `None`, because a share of nothing has no meaning.
2. `monthly_interest(principal, annual_rate=18)`: return one month of interest in rupees, rounded to 2 decimals. The rate is in percent per year, so divide by 12 and by 100. The first line still needs its default: add `=18` to `annual_rate`.
3. `emi(principal, annual_rate, months)`: return the monthly instalment, rounded to 2 decimals. With `r = annual_rate / 12 / 100`, the formula is `principal * r * (1 + r) ** months / ((1 + r) ** months - 1)`. If the rate is 0, the instalment is `principal / months`.
4. `overdue_bucket(days_late)`: return `"on time"` for 0 or less, `"1 to 30"`, `"31 to 60"` or `"over 60"`.
5. `summary(amounts)`: return three values, in this order: how many amounts there are, their total, and their average rounded to 2 decimals. For an empty list return `0, 0, None`.
6. `SHARE_EXAMPLES`: write your own small test. Fill this list with at least three examples for `share`, each one as `(part, whole, expected answer)`. The test uses your examples on a correct `share`, where all must agree, and on three broken ones. Your examples must catch every broken one: one does not multiply by 100, one does not round, and one crashes when `whole` is 0.
7. `approval_report(applications)`: which channel gets the most applications approved? You get a list of dictionaries, each with a `channel` and a `status`. Return a dictionary with each channel and its approved share, using your `share` function. The test also runs it on all 2,131 real applications.

## Test it

```bash
pytest python/03_functions
```

Only the first test runs at the start. When it passes, open `test_loans.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- If a test says it got `None`, look for a `return` that is missing or a `print` in its place.
- In question 6, choose numbers whose share is not a whole number. Only then does the missing rounding show.
- In question 7, you need two counts for each channel. Two dictionaries, filled in one loop, will do.
