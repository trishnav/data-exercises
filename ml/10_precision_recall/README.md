# 10 Precision and recall

A friend of Ravi sells him a model that is "88% accurate". You know that a model which never warns anybody would be about as accurate. Build the scores that show the difference, and use them on three ways to predict a bounce.

Fill in the functions in `metrics.py`. The top of the file is given. In questions 1 to 6, `y` holds 1 for a real bounce and 0 for none, and you write the counting yourself, without `sklearn.metrics`.

1. `confusion(y, flagged)`: `flagged` holds 1 where the model warned. Return a dictionary with the keys `tp`, `fp`, `fn` and `tn`, and whole numbers as values.
2. `accuracy(y, flagged)`: return the share of rows where the model was right.
3. `precision_and_recall(y, flagged)`: return both numbers in a tuple. When you would divide by zero, use 0.
4. `precision_at(y, chance, n)`: take the `n` rows with the highest chance and return the share of them that bounced.
5. `curve(y, chance)`: sort the rows from the highest chance to the lowest and walk down the list. Return a DataFrame with one row per step and the columns `precision` and `recall`: the values you get when you flag everything down to that row. No two chances are equal.
6. `average_precision(y, chance)`: return the mean of the precision at the rows that really bounced.
7. `compare(train, valid)`: return a dictionary with three average precisions on `valid`, rounded to 2 decimals. `luck` is the share of bounces. `rule` uses the column `past_bounces` in place of a chance. `model` uses `make_model()` fitted on `train`. Many EMIs have the same number of past bounces, so use `average_precision_score` from scikit-learn here, which handles equal values.

## Test it

```bash
pytest ml/10_precision_recall
```

Only the first test runs at the start. When it passes, open `test_metrics.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- Turn lists into arrays first with `np.asarray(y)`. Then `(y == 1) & (flagged == 1)` marks the rows where both are true.
- `np.argsort(-chance)` gives the positions that sort an array from high to low. Use the same positions to reorder `y`.
- `np.cumsum` is a running total. The number of rows you have seen after each step is 1, 2, 3 and so on.
