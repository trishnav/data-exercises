# 04 Train and test

Two managers each want a model. One wants house prices from income. The other, at Luit Finance, wants to know how much an applicant will ask for, also from income. You test both honestly and say which one is worth building.

Fill in the functions in `train_test.py`.

1. `split(table)`: split the rows at random with `train_test_split`. Put 20% in test and use `random_state=42`. Return the training table first, then the test table.
2. `shared_rows(train, test)`: return how many rows of `train` are also in `test`. Two rows are the same if they have the same index. After a good split, the answer is 0.
3. `average_error(actual, predicted)`: return the mean size of the errors, without their sign.
4. `baseline_error(train, test, label)`: for every row in `test`, predict the mean label of `train`. Return the average error of that guess.
5. `report(train, test, features, label)`: fit a `LinearRegression` on the training rows. Return a dictionary with the average error on `"train"` and on `"test"`, and the `"baseline"` error on test, in this order. Round each to a whole number.
6. `split_by_date(table, column, first_test_date)`: dates are text, such as 2026-07-01. Rows before the date go to train, all others to test. Return both.
7. `is_it_worth_it(train, test, features, label, smallest_gain)`: use question 5. Work out how many percent smaller the test error is than the baseline error, rounded to 1 decimal. Return this number and `True` if it is at least `smallest_gain`, otherwise `False`.

## Test it

```bash
pytest ml/04_train_test
```

Only the first test runs at the start. When it passes, open `test_train_test.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `train_test_split` returns two tables when you give it one.
- `train.index.isin(test.index)` gives a True or False for every training row, and you can add those up.
- Dates written as year-month-day compare correctly as text. `~mask` turns every True into False and the other way round.
- If the baseline error is 200 and yours is 150, the gain is 25 percent.
