# 17 Is the model fair?

A bank stops card clients who look risky. Before anyone uses the model, you check what its mistakes do to different groups. The data is `data/cards/card_clients.csv`: 30,000 real clients in Taiwan in 2005.

In every question, `actual` is 1 if the client missed the payment and 0 if they paid. `flagged` is True if we stopped them. Both may be lists, arrays or Series.

Fill in the functions in `fairness.py`.

1. `age_groups(ages)`: return a list with one text per age: `"under 30"`, `"30 to 44"` or `"45 and over"`.
2. `rates(actual, flagged)`: return a dictionary with three percentages, rounded to 1 decimal, in this order: `stopped` (of all clients, how many did we stop), `good_stopped` (of the clients who paid, how many did we stop) and `bad_caught` (of the clients who missed the payment, how many did we stop).
3. `rates_by_group(actual, flagged, group)`: return a DataFrame with one row per group, in alphabetical or number order. The columns are `clients` (how many), then the three from question 2.
4. `biggest_gap(table, column, minimum=100)`: take a table from question 3. Return the highest minus the lowest value of the column, rounded to 1 decimal. Leave out groups with fewer than `minimum` clients.
5. `possible_proxies(clients, column, features, strongest=2)`: which features could give the column away? Work out the correlation of each feature with the column. Return the names of the strongest, as a list, the strongest first. A strong minus counts as much as a strong plus.
6. `gap_after_training(train, test, features, cutoff)`: train a pipeline with `StandardScaler` and `LogisticRegression(max_iter=1000)` to predict `defaulted` from `features`. Flag the test clients with a risk of at least `cutoff`. Return the biggest gap in `good_stopped` between the values of `sex` in the test table. The test runs it with and without sex as a feature.
7. `cutoffs_for_same_catch(actual, risk, group, share)`: the bank asks what it would take to catch the same share of missed payments in each group. For each group, return the highest cutoff that still catches at least `share` of its bad cases, as a dictionary. A client is caught if their risk is at least the cutoff. This shows a price, it is not advice: two clients with the same risk would get different answers.

## Test it

```bash
pytest ml/17_fairness
```

Only the first test runs at the start. When it passes, open `test_fairness.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `np.asarray(x)` turns a list or a Series into an array. Then `flagged[actual == 0]` works for all of them.
- The mean of True and False values is the share of True.
- `clients[features].corrwith(clients[column])` gives all the correlations at once.
- For question 7, sort the risks of the bad cases from high to low. If you must catch 3 of them, which one gives you the cutoff? `np.ceil` rounds up.
