# 13 Forests and boosting

One tree is easy to read, but it changes a lot when the data changes a little. You grow a forest by hand from single trees, build a tiny boosting model, and then let four models compete on the bounces of Luit Finance.

Fill in the functions in `forests.py`. The top of the file is given. `make_model(last_step)` returns the usual Pipeline with your model as the last step. `X` and `y` are NumPy arrays.

1. `average_vote(chances)`: `chances` is a list of lists. Each inner list holds the chances one tree gives to the same rows. Return the mean chance of each row.
2. `bootstrap(n, rng)`: return `n` random row positions between 0 and `n - 1`. The same position may come more than once. `rng` is a generator from `np.random.default_rng`.
3. `left_out_share(n, rng)`: draw one bootstrap sample and return the share of the `n` rows that are not in it.
4. `grow_forest(X, y, trees, seed=0)`: make one generator from the seed. For each tree, draw a new bootstrap sample and fit a `DecisionTreeClassifier` on those rows, with `max_features="sqrt"`, `min_samples_leaf=20` and the number of the tree (0, 1, 2 and so on) as `random_state`. Return the list of fitted trees.
5. `forest_chance(forest, X)`: return the mean chance of a 1 over all trees.
6. `boost(X, y, rounds, learning_rate)`: here `y` holds numbers, not classes. Start with the mean of `y` as the prediction for every row. In each round, fit a `DecisionTreeRegressor(max_depth=1)` on the errors that are left (`y` minus the prediction), and add its prediction times the learning rate. Return the final predictions for `X`.
7. `compare_models(train, valid)`: fit four models on `train` and return a dictionary with their average precision on `valid`, rounded to 2 decimals. The keys are `logistic` (`LogisticRegression()`), `tree` (a `DecisionTreeClassifier` with `max_depth=3`), `forest` (a `RandomForestClassifier` with 100 trees and `min_samples_leaf=20`) and `boosting` (a `HistGradientBoostingClassifier` with `learning_rate=0.05` and `max_leaf_nodes=7`). Use `random_state=0` in the last three.

## Test it

```bash
pytest ml/13_forests
```

Only the first test runs at the start. When it passes, open `test_forests.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `np.mean(table, axis=0)` takes the mean down each column.
- `rng.integers(0, n, size=n)` draws whole numbers from 0 to `n - 1`.
- `X[rows]` with an array of positions takes those rows, repeats included. Use the same positions for `y`.
- `np.full(5, 2.5)` makes an array with 2.5 five times.
