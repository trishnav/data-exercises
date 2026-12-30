# 06 NumPy arrays

Luit Finance keeps its amounts in long columns of numbers. Answer questions about a whole column at once, without a loop.

Open `arrays.py` and fill in one function for each question. Delete `pass` when you start on a function.

In every question the inputs are already NumPy arrays, except in question 1.

1. `make_array(amounts)`: return the list `amounts` as a NumPy array.
2. `add_charge(amounts, percent)`: return an array where every amount has grown by `percent`. With `percent` 2, the amount 1000 becomes 1020. Round to 2 decimals.
3. `count_above(amounts, limit)`: return how many amounts are greater than `limit`. An amount equal to the limit doesn't count.
4. `average_above(amounts, limit)`: return the average of the amounts greater than `limit`, rounded to 2 decimals. Return `0.0` when there are none.
5. `label_sizes(amounts)`: return an array of the same length with the text `big` for 50000 or more, and `small` for the rest.
6. `average_score(scores)`: some scores are missing (`np.nan`). Return the average of the others, rounded to 1 decimal.
7. `branch_totals(table)`: `table` has one row for each branch and one column for each month. Return an array with one total for each branch.
8. `collection_rate(due, paid)`: `due` is what each customer had to pay and `paid` is what each one paid. Return the percent of all the money due that was paid, rounded to 1 decimal. Return `0.0` when nothing was due. Then look at the last line of the test: it runs your function on all 11,799 EMIs.

## Test it

```bash
pytest python/06_numpy
```

Only the first test runs at the start. When it passes, open `test_arrays.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- A mask such as `amounts > limit` can be added up, and it can also go in square brackets.
- `len(array) == 0` tells you that an array is empty.
- For question 8, add up first and divide after that. The average of each customer's percent is a different number.
