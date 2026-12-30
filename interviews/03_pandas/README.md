# Interview 03: pandas

The interviewer shares a notebook and says: "Write me a function for each of these." The questions use small tables, and the last one uses the real Luit Finance books.

**Time target: 50 minutes for all 6.** Set a timer. Write in `pandas_round.py`. None of the functions may change the DataFrame they are given.

1. `second_highest(df, column)` returns the second highest *different* value in a column. Values 90, 90, 70 give 70. Ignore missing values. If there is no second value, return `None`.
2. `all_copies(df, columns)` returns every row that shares its values in `columns` (a list of column names) with another row. Return all the copies, the first one too, in their original order.
3. `missing_from(left, right, key)` returns the rows of `left` whose value in the column `key` never appears in `right`. Both tables have the column. Keep only the columns of `left`, in the original order.
4. `top_n_per_group(df, group, value, n)` returns the `n` rows with the highest `value` in each group, with all columns. Sort by group (A to Z), then by the highest value. Number the index from 0.
5. `month_over_month(df, date_column, value_column)` returns one row for each month in the data, oldest first, with the columns `month` (text like `2026-01`), `total` (the sum of `value_column`) and `change_pct` (change from the row before in percent, 1 decimal, missing for the first month). The dates arrive as text.
6. `product_report(loans, emis)` answers the question "How much do we lend for each product, and where are instalments not paid?" Return one row for each product with `product`, `loans` (number of loans), `lent` (sum of `principal`) and `unpaid_pct` (percent of the product's instalments where `paid_on` is missing, 1 decimal). The highest `unpaid_pct` comes first. Number the index from 0.

## Test it

```bash
pytest interviews/03_pandas
```

Only the first test runs at the start. When it passes, open `test_pandas_round.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 6 pass and nothing is skipped.

## Hints

- Question 2: read what `keep` does in `duplicated()`.
- Question 4: sort first, then ask each group for its first rows.
- Question 5: `shift(1)` puts the value of the row above next to each row.
- Question 6: one loan has many instalments. If you join first and add up `principal` after, each loan is counted many times. The mean of a True/False column is a share.
