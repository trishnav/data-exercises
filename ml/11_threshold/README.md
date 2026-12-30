# 11 Choosing a cutoff

Your model gives every EMI a chance of a bounce. Ravi needs a decision: call or don't call. One call costs him ₹40. A bounce that nobody called about costs ₹400. Find the plan that costs the least.

Fill in the functions in `threshold.py`. In all of them, `y` holds 1 for a real bounce and `chance` holds what the model said. You can count on every call preventing the bounce, as in the lesson.

1. `decide(chance, cutoff)`: return an array with 1 where the chance is at least the cutoff, and 0 elsewhere.
2. `total_cost(y, flagged, call_cost, miss_cost)`: `flagged` holds 1 for every EMI you call about. Return the cost of all calls plus the cost of all missed bounces.
3. `break_even(call_cost, miss_cost)`: return the chance at which a call and no call cost the same on average.
4. `best_cutoff(y, chance, cutoffs, call_cost, miss_cost)`: try every cutoff in the list and return the one with the lowest total cost. If two cost the same, return the lower cutoff.
5. `cutoff_for_recall(y, chance, wanted)`: Ravi's boss says "find at least 80% of the bounces". Return the highest cutoff that reaches a recall of `wanted` or more. Try only values that appear in `chance`.
6. `calibration_table(y, chance, edges)`: cut the chances into groups with `pd.cut` and `edges`. Return a DataFrame with one row per group that is not empty, and the columns `rows` (how many), `predicted` (the mean chance) and `actual` (the share that bounced).
7. `plan(y_old, chance_old, y_new, chance_new, call_cost, miss_cost)`: find the best cutoff on the old months, trying 0.02, 0.03 and so on up to 0.60. Then use it on the new months. Return a dictionary with the keys `cutoff`, `call_everyone`, `call_nobody` and `use_model`. The last three are total costs on the new months.

## Test it

```bash
pytest ml/11_threshold
```

Only the first test runs at the start. When it passes, open `test_threshold.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- An array of True and False becomes 1 and 0 with `.astype(int)`.
- In question 4, go through the cutoffs from low to high and keep a new one only when it is cheaper, not when it is equal.
- `np.round(np.arange(0.02, 0.61, 0.01), 2)` makes the list for question 7.
- `groupby("group", observed=True)` leaves out the empty groups.
