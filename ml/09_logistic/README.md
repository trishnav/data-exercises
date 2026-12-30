# 09 Logistic regression

Ravi leads the collections team at Luit Finance. Before every due date his team can phone some customers and remind them. He asks you for a list, with the riskiest EMIs at the top. You build the parts of the model by hand, then let scikit-learn train it.

Fill in the functions in `logistic.py`. The top of the file is given: `FEATURES` holds the column names, and `make_model()` returns the unfitted Pipeline from the lesson.

1. `sigmoid(z)`: return 1 / (1 + e to the power of -z). It must work for one number and for a NumPy array.
2. `chance_of_bounce(values, weights, intercept)`: for one row, multiply each value by its weight, add everything up, add the intercept, and put the result through your sigmoid.
3. `split_by_date(emis)`: return three tables in a tuple. `train` has the due dates before 2026-05-01, `valid` has 2026-05-01 to 2026-07-31, and `test` has 2026-08-01 and later.
4. `log_loss(y, chance)`: for each row, take the chance the model gave to what really happened. That is `chance` when `y` is 1, and `1 - chance` when `y` is 0. Return the mean of minus the natural logarithm of those numbers. Write it yourself, without `sklearn.metrics`.
5. `times_the_odds(weight)`: return what the odds are multiplied by when the feature goes up by one step, rounded to 2 decimals.
6. `train_model(train)`: fit `make_model()` on the `FEATURES` of the table, with `bounced` as the target. Return the fitted model.
7. `call_list(model, emis, n)`: return a DataFrame with the columns `emi_id` and `chance`, holding the `n` EMIs with the highest chance of a bounce, highest first. Do not change `emis`.

## Test it

```bash
pytest ml/09_logistic
```

Only the first test runs at the start. When it passes, open `test_logistic.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `np.exp(x)` is e to the power of x. `np.log(x)` is the natural logarithm.
- `np.where(condition, a, b)` picks from `a` where the condition is true and from `b` where it is not.
- The dates are text in the form year-month-day, so `<` and `>=` work on them.
- `predict_proba` returns two columns. The second one is the chance of a 1.
