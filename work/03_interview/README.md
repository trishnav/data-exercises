# 03 Machine learning interview

The interviewer says: "Use NumPy only, no scikit-learn, and talk while you write." Each task checks if you understand what the library normally does for you.

**Time target: 75 minutes for all 8.** Set a timer. Write in `interview.py`. In all tasks, 1 means yes and 0 means no.

1. `precision_recall(y, guess)`: `y` is the truth, `guess` is the model's answer, both lists of 0 and 1. Return a tuple `(precision, recall)`. If one of them would divide by zero, use 0.0 for it.
2. `split(x, y, test_share, seed)`: `x` is a table, `y` an array. Shuffle the rows with `np.random.default_rng(seed)`. The test part has `round(len(x) * test_share)` rows. Return `x_train, x_test, y_train, y_test`.
3. `scale(x_train, x_test)`: subtract the mean of each column and divide by its standard deviation. Do it without a leak. If a standard deviation is 0, divide by 1. Return both tables.
4. `gini(y)`: return `1 - (share of 1)² - (share of 0)²`. An empty list gives 0.0.
5. `best_cut(x, y)`: find the best question "is x at most cut?" for a decision tree. Try the middle between each two neighbouring different values. The impurity of a cut is the Gini of both sides, each weighed by its share of the rows. Return `(cut, impurity)` for the lowest impurity, the first one if two are equal. Return `None` if there is no possible cut.
6. `fit_line(x, y, rate=0.1, steps=2000)`: find `weight` and `bias` of a line with gradient descent on the mean squared error. Start both at 0. Return `(weight, bias)`.
7. `auc(y, scores)`: take every pair of one 1 and one 0. Return the share of pairs in which the 1 has the higher score. A tie counts as half a pair.
8. `leak_suspects(table, target, limit=0.8)`: a colleague's model looks too good to be true. Work out the AUC of every number column alone. Return the names of the columns whose AUC is at least `limit`, or at most `1 - limit`, in the order of the table. Don't include `target` itself.

## Test it

```bash
pytest work/03_interview
```

Only the first test runs at the start. When it passes, open `test_interview.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- Question 2: `permutation(len(x))` gives the row numbers in a random order. Use the same order for `x` and `y`.
- Question 5: `np.unique(x)` is sorted and has each value once.
- Question 6: the gradient of the weight is `2 * mean(error * x)`, and of the bias `2 * mean(error)`.
- Question 7: `ones[:, None] - zeros[None, :]` is a table with the difference of every pair.
