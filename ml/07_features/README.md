# 07 Preparing features

Luit Finance wants to know how much money the branches need next week. So it wants to predict how much each applicant will ask for. The table has missing credit scores and words such as `phone` and `farmer`. You prepare the columns by hand first, then build a pipeline that does it all.

Fill in the functions in `features.py`. The lists `NUMBERS` and `WORDS` at the top name the columns you need in questions 7 and 8.

1. `missing_columns(table)`: return a list with the names of the columns that have at least one missing value.
2. `fill_from_train(train, test, column)`: return copies of both tables. Fill the missing values of `column` in both with the median of the training rows.
3. `scale_from_train(train, test, column)`: return copies of both tables with `column` scaled: minus the mean, divided by the standard deviation, both taken from the training rows. Use `.std(ddof=0)`, the kind that scikit-learn uses.
4. `category_columns(table, column, categories)`: return a copy with one new column for each category in the list, named like `product_bike`. It holds 1 if the row has that category and 0 if not. Remove the old column. A category that is not in the list gets only zeros.
5. `build_prepare(numbers, words)`: both are lists of column names. Return a `ColumnTransformer` that first fills the numbers with the median and scales them, and then one-hot encodes the words. An unknown word must not stop it.
6. `build_model(numbers, words)`: return one pipeline with the preparation and a `LinearRegression`.
7. `amount_report(applications, customers)`: join the two tables. Split with 20% test rows and `random_state=42`. Train your model to predict `amount_asked`. Return a dictionary with the mean absolute error on the test rows, first `"baseline"` (always guess the mean of train), then `"model"`. Round both to whole numbers.
8. `expected_cash(model, new)`: `new` holds new applicants, and `model` is already trained. Return the total amount they will probably ask for, as a whole number (`int`).

## Test it

```bash
pytest ml/07_features
```

Only the first test runs at the start. When it passes, open `test_features.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- `table.isna().any()` gives a True or False for each column.
- `(column == "bike").astype(int)` turns True and False into 1 and 0.
- `SimpleImputer`, `StandardScaler` and `OneHotEncoder` are already imported. The lesson shows how they fit together.
- If question 8 fails on an unknown word, look at how you made the `OneHotEncoder` in question 5.
