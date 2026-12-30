# 04 Testing a difference

At Luit Finance, the first EMI (the monthly payment on a loan) is late more often on phone loans than on bike loans. Is that a real difference, or could it be luck? You build a small tool that answers this, then use it on two real questions.

Fill in the functions in `testing.py`.

1. `difference(a, b)`: return the mean of `a` minus the mean of `b`. Both are lists or Series of numbers.
2. `shuffled_difference(a, b, rng)`: put both groups into one pile, shuffle it with `rng.permutation`, and deal it out again. The first `len(a)` values are the new first group, the rest are the new second group. Return their difference, with the same sign rule as question 1.
3. `p_value_by_shuffling(a, b, shuffles=2000, seed=1)`: make the generator with `np.random.default_rng(seed)`. Do the shuffle `shuffles` times. Count the shuffled differences that are at least as big as the real one, in either direction. Return (count + 1) / (shuffles + 1).
4. `p_value_by_t_test(a, b)`: return the p-value from `stats.ttest_ind`, with `equal_var=False`.
5. `first_emi_late(emis, loans, product)`: look only at EMI number 1 of the loans of one product. Return a Series with one value per loan: 1 if that EMI was late, 0 if not. Late means paid after the due date, or not paid at all.
6. `compare_products(emis, loans, first, second)`: use question 5 for two products and return a dictionary with these keys, in this order: `first` and `second` (the percent of loans that were late), `difference` (first minus second, in points) and `p_value` (from the t-test, on the 0 and 1 values). Round the first three to 1 decimal and the p-value to 3. Work out the difference before you round.
7. `verdict(difference, p_value, smallest_that_matters)`: return one of three sentences. A p-value of 0.05 or more gives `"not enough evidence"`. Otherwise, a difference smaller than `smallest_that_matters`, in either direction, gives `"real but too small to matter"`. Anything else gives `"real and big enough to matter"`.
8. `age_verdict(calls, smallest_that_matters)`: the table is `data/bank/bank_calls.csv`, where `y` is `yes` or `no`. The bank wonders if it should choose people by age. Return a tuple: the mean age of people who said yes minus the mean age of people who said no, rounded to 1 decimal, and the verdict for it.

## Test it

```bash
pytest stats/04_testing
```

Only the first test runs at the start. When it passes, open `test_testing.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- `np.concatenate([a, b])` puts two groups into one array. `mixed[:3]` is the first three values, `mixed[3:]` is the rest.
- "In either direction" means you compare absolute values. `abs(-4)` is 4.
- An empty `paid_on` is never "after" a date, so check for it separately.
- The functions can use each other. Question 8 needs only a few lines.
