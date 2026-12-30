# 14 Cross-validation and tuning

You changed one setting and the score went from 0.30 to 0.32. Is the model better, or did you get easy months? Build cross-validation by hand, use it to tune the model for Luit Finance, and open the test set once at the end.

Fill in the functions in `cross_validation.py`. The top of the file is given. In question 2, `X` and `y` are NumPy arrays.

1. `make_folds(n, k)`: cut the positions 0 to `n - 1` into `k` parts in order, as equal as possible. The first parts take the rows that are left over. Return a list of arrays.
2. `cross_validate(model, X, y, k)`: use your folds. For each fold, fit a fresh copy of the model on all other rows, and take its accuracy on the fold. Return the `k` scores in a list. Do not use `cross_val_score`.
3. `month_folds(due_dates, k)`: every month has one due date. For each of the last `k` due dates, oldest first, return a tuple: the positions of all rows with an earlier due date, and the positions of the rows with this due date. Return the tuples in a list.
4. `summary(scores)`: return the mean and the standard deviation, both rounded to 3 decimals. Use `np.std` as it is.
5. `tune(train, grid, folds)`: run a `GridSearchCV` on `make_model(HistGradientBoostingClassifier(random_state=0))`. Use `grid` as the settings to try, `folds` as `cv`, and score with average precision. Fit it on the `FEATURES` and `bounced` of `train`, and return the fitted search.
6. `final_exam(emis, first_test_day, grid)`: use only the rows before `first_test_day` to choose a model, with the last 5 months as folds. Tune the boosting model with `grid`. Take the mean `cross_val_score` of the plain logistic regression, `make_model()`, on the same folds. The higher average precision wins. If they are equal, take the logistic regression. Then score the winner, fitted on all rows before `first_test_day`, once on the rows from that day on. Return a dictionary with `winner` (`"boosting"` or `"logistic"`), `cv_score` (the winner's), `test_score` and `rule_score` (the average precision of `past_bounces` alone on the test rows). Round the three scores to 2 decimals.

## Test it

```bash
pytest ml/14_cross_validation
```

Only the first test runs at the start. When it passes, open `test_cross_validation.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 6 pass and nothing is skipped.

## Hints

- `np.array_split` cuts an array into nearly equal parts.
- `np.setdiff1d(a, b)` returns the values of `a` that are not in `b`.
- `np.where(condition)[0]` gives the positions where the condition is true. Make an array from the dates first.
- In `make_model()` the model is the step called `model`. That is why the grid uses names like `model__max_iter`, with two underscores.
- A fitted search predicts with its best model, which it has already refitted on all rows you gave it.
