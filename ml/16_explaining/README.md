# 16 Explaining a model

Luit Finance has a model that says how likely it is that an EMI bounces. The branch wants to know what the model looks at, and what to tell a customer who asks "why me?". You build the tools by hand, so they work with any model.

Fill in the functions in `explaining.py`. In questions 3 to 6, `model` is a fitted model. `model.predict_proba(X)[:, 1]` gives the risk of each row.

1. `coefficient_table(names, coefficients)`: return a Series with the names as index. The strongest coefficient comes first. Ignore the sign when you sort, but keep it in the table.
2. `odds_multiplier(coefficient)`: by how much are the odds multiplied when the feature goes up by one step? Round to 2 decimals and return a `float`.
3. `score_drop(model, X, y, column, score, rng)`: work out `score(y, risks)`. Then shuffle one column of a copy of `X` with `rng.permutation`, and work it out again. Return the first score minus the second.
4. `importance_table(model, X, y, repeats=5, seed=0)`: use `permutation_importance` from scikit-learn with average precision. Return a Series with the mean drop of each column, the biggest first.
5. `average_risk(model, X, column, values)`: for each value in `values`, give it to every row of a copy and take the mean of the risks. Return the list of means.
6. `effects(model, row, typical)`: `row` is a table with one customer, `typical` holds one typical value per column. For each column, change only that value to the typical one. The effect is the real risk minus the new risk. Return a Series, the highest effect first.
7. `customer_message(customer_effects, wording, top=2, smallest=0.01)`: `customer_effects` is a Series like the one from question 6, already sorted. `wording` gives a piece of text for each column. Use only effects of at least `smallest`, and not more than `top` of them. Return `"The main reasons: A and B."`, or `"The main reasons: A."` for one reason. If there is none, return `"Nothing in your record stands out."`

## Test it

```bash
pytest ml/16_explaining
```

Only the first test runs at the start. When it passes, open `test_explaining.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `sort_values(key=abs)` sorts by size without the sign.
- `X.copy()` gives you a table that you can change safely. Make a fresh copy for each change.
- The result of `permutation_importance` has a part called `importances_mean`.
- `" and ".join(["A", "B"])` gives `"A and B"`. What does it give for a list with one text?
