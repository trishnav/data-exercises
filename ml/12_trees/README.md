# 12 Decision trees

Ravi likes your model, but he wants a rule that fits on a sticky note. You write the search for the best question yourself, then let scikit-learn grow trees of different depths.

Fill in the functions in `trees.py`. In all questions a row goes left when its value is smaller than or equal to the cut, and right when it is bigger.

1. `gini(y)`: `y` holds 0s and 1s. Return the Gini impurity, 2 × p × (1 - p), where p is the share of 1s. An empty group has 0.
2. `split_gini(values, y, cut)`: split the rows at the cut. Return the Gini of the two groups together, where each group counts by its number of rows.
3. `best_split(values, y)`: try every cut that lies halfway between two neighbouring different values. Return a tuple with the cut that gives the lowest Gini, and that Gini. If two cuts are equal, return the smaller cut.
4. `first_question(table, columns, target)`: find the best split of each column. Return a tuple with the name of the best column and its cut.
5. `follow_the_tree(past_bounces, bounced_last, bureau_score)`: return the chance that this small tree gives.

   ```text
   past_bounces <= 2.50
   |--- yes: bounced_last <= 0.50
   |         |--- yes: chance 0.10
   |         |--- no:  chance 0.20
   |--- no:  bureau_score <= 650
             |--- yes: chance 0.60
             |--- no:  chance 0.35
   ```

6. `depth_scores(train, valid, depths)`: for each depth, fit a `DecisionTreeClassifier` with that `max_depth` and `random_state=0` on the `NUMBERS` columns of `train`. Return a DataFrame with one row per depth and the columns `depth`, `train` and `valid`. The last two hold the average precision on each table, rounded to 3 decimals.
7. `check_the_rule(emis)`: the sticky note says "call if there are at least 3 past bounces and the last EMI bounced". Return a dictionary with `calls` (how many EMIs fit the rule), `precision` and `recall`, the last two rounded to 2 decimals.

## Test it

```bash
pytest ml/12_trees
```

Only the first test runs at the start. When it passes, open `test_trees.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `np.unique(values)` returns the different values, sorted.
- Keep the best result so far in a variable. Start it with `None` and replace it only when a new score is lower.
- `np.mean` of 0s and 1s is the share of 1s. It can't work on an empty group, so check the length first.
