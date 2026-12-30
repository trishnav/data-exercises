# 13 Matplotlib

The Luit Finance branch managers don't read tables. They look at pictures. Draw them five charts and save them as images.

Fill in the functions in `charts.py`. Each chart function gets DataFrames, makes a new figure with `plt.subplots()`, and ends with `return ax`. Don't call `plt.show()` inside a function. The tests look at the chart you return, so copy the titles and labels exactly.

1. `empty_chart()`: an empty chart with the title `My first chart`.
2. `applications_chart(applications)`: vertical bars, one per product, with the number of applications, most first. Title `Applications by product`, x label `Product`, y label `Applications`.
3. `loans_per_month_chart(loans)`: one line with the number of loans given out in each month, oldest month first. A month is the first 7 characters of `disbursed_on`, like `2026-05`. Title `Loans given out per month`, x label `Month`, y label `Loans`. The y-axis starts at 0.
4. `income_chart(customers)`: horizontal bars with the median `monthly_income` of each occupation, the highest at the top, and the value written next to each bar. Title `Median monthly income by occupation`, x label `Rupees per month`.
5. `save_chart(ax, path)`: save the figure of `ax` as an image at `path`.
6. `late_emi_chart(emis, loans)`: which product has the most late EMIs? Vertical bars with the percent of EMIs that are late for each product, rounded to 1 decimal, highest first. An EMI is late when `paid_on` is after `due_date`, or when `paid_on` is missing. Write a title that names the worst product. x label `Product`, and a y label with `%` in it. Give the first bar its own colour and all the others the same quiet colour.

## Test it

```bash
pytest python/13_matplotlib
```

Only the first test runs at the start. When it passes, open `test_charts.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 6 pass and nothing is skipped.

## See your charts

The tests check your charts without showing them. To look at one, try it in a notebook, or save it with your own `save_chart` and open the image.

## Hints

- `value_counts()` already sorts from most to least. For months you want `sort_index()` after it.
- `ax.barh` draws the first row at the bottom.
- Every Axes knows its figure: `ax.figure`.
- The dates are text like `2026-05-31`. Text in this form sorts like dates, so `>` works on it. A comparison with a missing value is `False`, so check for missing dates on their own.
