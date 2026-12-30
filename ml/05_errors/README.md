# 05 Measuring error

A bank in California wants to use the house price model from the last lessons. Before it does, it asks four things: how wrong is it, does it lean to one side, how often is it close enough, and where is it worst? You build the tools that answer.

Fill in the functions in `errors.py`. `actual` and `predicted` are arrays or Series of the same length.

1. `mae(actual, predicted)`: return the mean absolute error. Do questions 1 to 3 without scikit-learn.
2. `rmse(actual, predicted)`: return the root mean squared error.
3. `r_squared(actual, predicted)`: return R².
4. `lean(actual, predicted)`: return `"too high"` if the predictions are above the real values on average, `"too low"` if they are below, and `"balanced"` if the average difference is exactly 0.
5. `share_within(actual, predicted, percent)`: return the percent of rows whose error is at most `percent` percent of the real value. Round to 1 decimal.
6. `scorecard(actual, predicted)`: use scikit-learn this time. Return a dictionary with the keys `"mae"` and `"rmse"`, rounded to 1 decimal, and `"r2"`, rounded to 3.
7. `errors_by_group(groups, actual, predicted)`: `groups` holds the group of each row, such as `INLAND`. Return a table with the columns `group`, `rows` (how many) and `mae`. The group with the largest error comes first.
8. `worst_group(groups, actual, predicted, smallest=100)`: return the name of the group with the largest error. Leave out groups with fewer than `smallest` rows.

## Test it

```bash
pytest ml/05_errors
```

Only the first test runs at the start. When it passes, open `test_errors.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- For R², work out two sums first: the squared errors of the model, and the squared errors of always guessing the mean.
- With a real value of 200 and `percent` 10, an error of up to 20 is close enough.
- In question 7, put the groups and the absolute errors in one DataFrame, then group it.
- Question 8 needs only the table from question 7 and one filter.
