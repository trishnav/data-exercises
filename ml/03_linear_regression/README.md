# 03 Linear regression

An estate agent in California in 1990 wants to know which areas are cheap for the income of the people who live there. You fit the line by hand first, then with scikit-learn, and end with a list of areas to visit.

Fill in the functions in `linear_regression.py`.

1. `predict(x, weight, bias)`: return the predictions of the line for the array `x`.
2. `residuals(actual, predicted)`: return actual minus predicted for every row.
3. `fit_line(x, y)`: return two values, the weight and the bias of the line with the smallest mean squared error. Use the two formulas from the lesson, not scikit-learn.
4. `fit_model(table, features, label)`: `features` is a list of column names and `label` is one column name. Return a trained `LinearRegression`.
5. `read_weights(model, features)`: return a dictionary with one key for each feature, holding its weight, and a last key `"bias"`. Round everything to 2 decimals.
6. `effect(model, area, column, amount)`: `area` is a table with one row that holds all the features. Return how much the prediction changes when `column` goes up by `amount` and everything else stays the same. Round to 2 decimals.
7. `cheapest_for_their_income(table, features, label, n=5)`: fit a model on the whole table, add a column `residual`, and return the `n` rows whose real price is furthest below the prediction. The lowest residual comes first.

## Test it

```bash
pytest ml/03_linear_regression
```

Only the first test runs at the start. When it passes, open `test_linear_regression.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- In question 3, make `x - x.mean()` first and give it a name. You need it twice.
- `model.coef_` holds the weights in the same order as your list of features. `float()` turns a NumPy number into a plain one.
- A change to `table.copy()` does not touch the original table.
- Question 7 uses questions 2 and 4.
