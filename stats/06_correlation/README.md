# 06 Correlation

Someone at Luit Finance found that small loans are paid late more often than large ones, and wants to stop giving small loans. You check if the size of the loan is really the reason.

Fill in the functions in `correlation.py`. `df` is always a DataFrame, and `x` and `y` are names of columns.

1. `pearson(df, x, y)`: return the Pearson correlation of the two columns, rounded to 2 decimals.
2. `spearman(df, x, y)`: the same with the Spearman correlation.
3. `scatter(df, x, y)`: draw a scatter chart with `x` across and `y` up. Label the two axes with the column names and give the chart the title `y against x`, using the real names, for example `late_share against principal`. Return the axes.
4. `pearson_without_top(df, x, y, rows)`: leave out the `rows` rows with the largest `y`, then return the Pearson correlation of the rest, rounded to 2 decimals.
5. `add_late_share(loans, emis)`: return the loans with a new column `late_share`: the share of that loan's EMIs that were late, between 0 and 1. Late means paid after the due date, or not paid at all. Leave out loans that have no EMI yet.
6. `pearson_by_group(df, x, y, group)`: return a dictionary from each value of the column `group` to the Pearson correlation inside that group, rounded to 2 decimals.
7. `small_and_large(df)`: `df` is the table from question 5. For each product, find the median `principal` of that product. Loans at or below it are small, the others are large. Return a dictionary from product to a tuple: the mean `late_share` of the small loans and of the large loans, both in percent with 1 decimal. Then answer the manager: should they stop giving small loans?

## Test it

```bash
pytest stats/06_correlation
```

Only the first test runs at the start. When it passes, open `test_correlation.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `df["a"].corr(df["b"])` gives Pearson. It has a `method` option.
- `fig, ax = plt.subplots()` gives you the axes to draw on.
- For question 5, the mean of a column of 0 and 1 is a share. Group by loan, then merge.
- `for name, rows in df.groupby("product"):` gives you each group in turn.
