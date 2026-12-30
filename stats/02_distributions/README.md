# 02 Distributions

Luit Finance wants to flag unusual customers and plan its reminder calls. For both you need the shape of the data, not only its average.

Fill in the functions in `distributions.py`. `values` is always a pandas Series of numbers without missing values. Don't round unless a task says so.

1. `share_below(values, limit)`: the share of values lower than `limit`, as a number between 0 and 1.
2. `count_in_bins(values, edges)`: `edges` is a list like `[0, 10, 20]`, which means two bins. Return a list with the count in each bin.
3. `share_within(values, steps)`: the share of values at most `steps` standard deviations away from the mean, on either side.
4. `z_scores(values)`: a Series with the z-score of each value.
5. `fences(values)`: the lower and the upper fence of the 1.5 x IQR rule, in that order.
6. `outliers(df, column)`: the rows of `df` whose value in `column` is below the lower fence or above the upper fence. A value exactly on a fence is not an outlier.
7. `tail(values)`: work out (mean - median) / standard deviation. Return `"right"` when it is more than 0.1, `"left"` when it is less than -0.1, and `"even"` in between.
8. `lateness_bands(days)`: `days` holds the days late of each paid EMI, where 0 or less means on time. The manager wants to know how many late payers a first reminder could reach. Look only at the late ones. Return a dictionary with the keys `"1-7"`, `"8-30"` and `"over 30"` and the percent of late EMIs in each band, 1 decimal.

## Test it

```bash
pytest stats/02_distributions
```

Only the first test runs at the start. When it passes, open `test_distributions.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- The mean of a True and False Series is the share of True.
- `np.histogram` returns two things: the counts and the edges. `.tolist()` turns an array into a list.
- `.abs()` drops the minus sign, so a distance to the left counts like a distance to the right.
- Use your own `fences` inside `outliers`.
