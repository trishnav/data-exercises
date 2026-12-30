# 19 Saving and loading a model

Luit Finance wants to use the bounce model in an app. You save it in a file, check that it survived, and write a predict function that refuses nonsense.

Fill in the functions in `saving.py`. `FEATURES` and `LIMITS` are at the top of the file. Use them.

1. `train_model(emis)`: return one fitted pipeline made with `make_pipeline`: `SimpleImputer(strategy="median")`, `StandardScaler()` and `LogisticRegression(max_iter=1000)`. It predicts `bounced` from `FEATURES`.
2. `save_pack(model, path)`: save a dictionary at `path` with joblib. The keys are `model`, `features` (the list) and `sklearn` (the version of scikit-learn, from `sklearn.__version__`).
3. `same_predictions(model, path, rows)`: load the pack from `path`. Return `True` if its model gives the same `predict_proba` for the rows as the model in memory, else `False`.
4. `version_warning(pack)`: if the pack was saved with the version that is running now, return an empty string. Otherwise return, with the two versions: `"Saved with scikit-learn 1.2.0, but this is 1.10.0. Train the model again."`
5. `find_problems(values)`: `values` is a dictionary, such as `{"past_bounces": 1, ...}`. Go through `LIMITS` in order and return a list with every problem you find. For each name, there is at most one of these texts:
   - `"past_bounces is missing"` if the name is not in the dictionary
   - `"past_bounces must be a number"` if the value is not an `int` or `float`
   - `"past_bounces must be between 0 and 60"` if it is outside the limits. The limits themselves are allowed.

   One exception: `bureau_score` may be `None`, because some customers have no score. That is not a problem.
6. `predict_risk(pack, values)`: if there are problems, raise a `ValueError` with all of them, joined by `"; "`. Otherwise return the risk from 0 to 1, rounded to 3 decimals. The order of the names in `values` must not matter.

## Test it

```bash
pytest ml/19_saving
```

Only the first test runs at the start. When it passes, open `test_saving.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 6 pass and nothing is skipped.

## Hints

- `np.allclose(a, b)` says if two arrays are the same, apart from tiny rounding.
- `isinstance(3, (int, float))` is True, and `isinstance("3", (int, float))` is False.
- `pd.DataFrame([values])` makes a table with one row from a dictionary. Then pick the columns in the right order. `.astype(float)` turns `None` into a gap that the pipeline can fill.
- The tests save to a temporary folder, so no model file lands in your repository.
