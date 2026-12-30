# 15 Explore

You open a new table every week in a data job, and the first look is always the same. Write six small functions that do this first look on any table.

Fill in the functions in `explore.py`. Each one must work on every table, so use the names you are given (`df`, `column`, `group`) and never a fixed column name.

1. `shape_of(df)`: return the number of rows and columns, like `(1803, 8)`.
2. `missing_percent(df)`: a Series with the percent of missing values per column, rounded to 1 decimal, highest first. Leave out columns where nothing is missing.
3. `count_repeats(df, ignore)`: how many rows repeat an earlier row? `ignore` is a list of columns to leave out before you compare, for example `["customer_id"]`. It can be empty. Return a whole number.
4. `number_column(df, column)`: a dictionary with the keys `min`, `median`, `max` and `missing` for one column of numbers. `missing` is a count.
5. `text_column(df, column)`: a DataFrame with one row per value and the columns `count` and `percent` (of all rows, 1 decimal), most common first. Missing values get their own row.
6. `rate_by_group(df, group, flag, smallest)`: `flag` is a column of True and False. Return a DataFrame with one row per group and the columns `rows` and `percent` (the percent of True, 1 decimal), highest percent first. Leave out groups with fewer than `smallest` rows. The test uses it on a real question: through which channel do most customers drop their application halfway?

## Test it

```bash
pytest python/15_explore
```

Only the first test runs at the start. When it passes, open `test_explore.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 6 pass and nothing is skipped.

## Hints

- `isna()` gives True and False. The mean of True and False is the share of True.
- `drop(columns=[])` is allowed and removes nothing.
- `value_counts` hides missing values unless you tell it not to. Look for `dropna` in its documentation.
- For the last one, `agg(["size", "mean"])` gives you both numbers at once.
