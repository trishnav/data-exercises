# 08 Overfitting

A start-up has the prices of only 200 areas and wants a clever model. You show them where clever turns into nonsense, and how to choose a model that holds up on new areas.

Fill in the functions in `overfitting.py`.

1. `powers(x, degree)`: `x` is a NumPy array. Return a table with one row for each value and the columns x, x², x³ and so on, up to `degree`.
2. `split_three(table)`: return train, validation and test, with 60%, 20% and 20% of the rows. Split off the test rows first, then split the rest. Use `random_state=42` both times.
3. `build_model(degree)`: return a pipeline with a `StandardScaler`, `PolynomialFeatures` up to `degree` and without the bias column, one more `StandardScaler`, and a `LinearRegression`.
4. `errors_by_degree(train, validation, features, label, degrees)`: for each degree in the list, fit the model of question 3 on the training rows. Return a DataFrame with the columns `degree`, `train` and `validation`. The last two hold the mean absolute errors, not rounded.
5. `best_degree(errors)`: `errors` is a table like the one from question 4. Return the degree with the lowest validation error, as an `int`. If two are equal, return the smaller degree.
6. `diagnose(train_error, validation_error, baseline)`: return `"underfitting"` if the training error is more than 0.9 times the baseline. Otherwise return `"overfitting"` if the validation error is more than 1.2 times the training error. Otherwise return `"fine"`. The two limits are our choice for this exercise.
7. `build_ridge(degree, alpha)`: the pipeline from question 3, with `Ridge` and this `alpha` at the end.
8. `choose_alpha(train, validation, test, features, label, degree, alphas)`: fit `build_ridge` on the training rows for each alpha. Choose the alpha with the lowest mean absolute error on validation. Return two values: this alpha, and the error of its model on test, rounded to 1 decimal.

## Test it

```bash
pytest ml/08_overfitting
```

Only the first test runs at the start. When it passes, open `test_overfitting.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- `np.column_stack` takes a list of columns and puts them side by side.
- After you take 20% away, 80% is left. Which part of 80 is 20?
- In question 4, collect one dictionary for each degree in a list, then make the DataFrame at the end.
- In question 8, the test rows are used once, after the choice. If you look at them inside the loop, they are no longer a fair test.
