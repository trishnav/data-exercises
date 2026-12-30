# 18 Clustering

The manager of Luit Finance asks: "What kinds of customers do we have?" First you write k-means by hand on a few points. Then you let scikit-learn find groups among the real customers and describe them.

Fill in the functions in `clustering.py`.

1. `distance(a, b)`: return the straight-line distance between two points. A point is a list of numbers and may have any length.
2. `nearest(points, centres)`: for each point, return the position (0, 1, ...) of its nearest centre, as a list.
3. `move_centres(points, labels, k)`: return a NumPy array with `k` rows. Row 0 is the mean of the points with label 0, and so on.
4. `k_means(points, centres)`: start with the given centres. Repeat question 2 and question 3 until no point changes its group. Return the labels and the centres. You may assume that no group becomes empty.
5. `customer_table(customers, loans, emis)`: return a table with `customer_id` as index and three columns: `monthly_income`, `borrowed` (the sum of `principal` over the loans) and `late_share` (the share of the customer's EMIs that were late, from 0 to 1). Late means paid after the due date, or not paid at all. Leave out customers without a loan or without an EMI.
6. `find_groups(table, k)`: scale the table with `StandardScaler`. Return the labels from `KMeans` with `n_init=10` and `random_state=0`.
7. `silhouettes(table, choices)`: return a dictionary with the silhouette score for each number of groups in `choices`, rounded to 2 decimals. Use the scaled table.
8. `describe_groups(table, labels)`: return one row per group, the largest group first. The columns are `customers` (how many), `share` (percent of all customers, 1 decimal), and then the median of each column of the table.

When all tests pass, run question 8 on the real customers with 4 groups. Write one sentence per group for the manager and put it in your pull request.

## Test it

```bash
pytest ml/18_clustering
```

Only the first test runs at the start. When it passes, open `test_clustering.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- `np.argmin([5, 2, 9])` gives 1, the position of the smallest value.
- In question 4, keep the old labels, so that you can compare them with the new ones. `while True:` with a `return` inside is fine.
- In question 5, the EMIs don't have a `customer_id`. The loans do.
- `table.groupby(labels)` works with labels that are not a column of the table.
