# 03 Confidence

A branch manager says: "My branch approves 81% of applications, the others only 74%. We are the best." The branch has decided 21 applications. Build the tools that show how much such a number can wobble.

Fill in the functions in `confidence.py`. Don't round unless a task says so. Shares are numbers between 0 and 1.

1. `standard_error(values)`: the standard deviation of a Series divided by the square root of its count.
2. `mean_interval(values)`: the low and the high end of the 95% interval for the mean, with 1.96 standard errors on each side.
3. `share_interval(yes, total)`: the low and the high end of the 95% interval for a share, where `yes` out of `total` said yes.
4. `many_sample_means(values, size, times, seed)`: make a random generator with `np.random.default_rng(seed)`. Draw `times` samples of `size` values with `rng.choice(values, size)`. Return a list with the mean of each sample.
5. `hit_rate(values, size, times, seed)`: draw samples in the same way. For each one, work out the interval with your `mean_interval`. Return the share of samples whose interval contains the true mean of `values`.
6. `approval_by_branch(applications)`: look only at applications that are approved or rejected, not dropped. Return a DataFrame with `branch_id` as the index and four columns: `decided` (how many), `percent` (the percent approved), `low` and `high` (its 95% interval, in percent). Round the last three to 1 decimal. Then look at the row of branch 8. Is the manager right?

## Test it

```bash
pytest stats/03_confidence
```

Only the first test runs at the start. When it passes, open `test_confidence.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 6 pass and nothing is skipped.

## Hints

- `x ** 0.5` is the square root of x.
- Make the generator once, before the loop. If you make it inside the loop, every sample is the same.
- `rng.choice` gives a NumPy array. Turn it into a Series with `pd.Series(...)` before you give it to `mean_interval`.
- `share_interval` also works on two columns at once, because pandas does arithmetic row by row.
