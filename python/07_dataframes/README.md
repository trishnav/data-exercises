# 07 Your first DataFrame

A folder of CSV files has arrived from Luit Finance. Load a table, look at it, and answer the first questions anyone would ask.

Open `dataframes.py` and fill in one function for each question. Delete `pass` when you start on a function.

Every function that returns a table must have the columns in the order given here. The index (the row labels on the left) is not checked, unless the question talks about it. Never change the table you receive.

1. `load_table(path)`: read the CSV file at `path` and return it as a DataFrame.
2. `table_size(df)`: return the number of rows and the number of columns as a tuple, such as `(1330, 10)`.
3. `column_average(df, column)`: `column` is the name of a column. Return its average, rounded to 2 decimals. Missing values are left out.
4. `count_missing(df, column)`: return how many values are missing in that column.
5. `add_yearly_income(customers)`: return a copy of the table with a new last column `yearly_income`, which is `monthly_income` times 12.
6. `biggest_loans(loans, n)`: return the `n` loans with the largest `principal`. Columns: `loan_id`, `product`, `principal`. Biggest first, and when two are equal, the lower `loan_id` first. Number the rows from 0 again.
7. `channel_share(applications)`: which way do people apply most? Return a Series with the percent of all applications for each `channel`, biggest first, rounded to 1 decimal.

## Test it

```bash
pytest python/07_dataframes
```

Only the first test runs at the start. When it passes, open `test_dataframes.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- The names inside the brackets can be a variable: `df[column]`.
- `sort_values` takes a list of columns, and `ascending` takes a list with one True or False for each.
- `value_counts` can return shares in place of counts. A share of 0.5 is 50 percent.
