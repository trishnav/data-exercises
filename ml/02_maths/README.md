# 02 The maths you need

You build seven small tools: a line, its slope, a dot product, a whole table of predictions and one number for how wrong they are. Every model in this path uses these tools inside.

Fill in the functions in `maths.py`.

1. `line(x, weight, bias)`: return `weight` times `x` plus `bias`. It must work for one number and for a NumPy array.
2. `slope(x1, y1, x2, y2)`: return the slope of the line through the points (x1, y1) and (x2, y2).
3. `slope_at(function, x, step=0.001)`: return about how steep `function` is at `x`. Compare its value a little to the right, at `x + step`, with its value a little to the left, at `x - step`. The two places are `2 * step` apart.
4. `dot(a, b)`: return the dot product of two vectors of the same length. Do it by hand: no `np.dot` and no `@`.
5. `predict_all(table, weights, bias)`: `table` has one row for each house and one column for each feature. Return an array with one prediction for each row. The inputs can be plain lists. You may use `@` now.
6. `mean_squared_error(actual, predicted)`: return the mean of the squared errors. The inputs can be plain lists.
7. `best_line(x, y, lines)`: `lines` is a list of pairs (weight, bias). Return the pair with the smallest mean squared error on the points. The test asks which of four lines fits the prices in 20,640 areas of California best.

## Test it

```bash
pytest ml/02_maths
```

Only the first test runs at the start. When it passes, open `test_maths.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- In question 3, `function` is a function that you were given. You call it like any other: `function(x + step)`.
- `zip(a, b)` walks through two lists together and gives you one pair at a time.
- `np.array(...)` turns a list into an array, and leaves an array as it is.
- For question 7, keep the best pair so far in a loop. Or use `min` with a `key`, as you did with `sorted` and `lambda`.
