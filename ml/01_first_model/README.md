# 01 Your first model

A customer walks into a Luit Finance branch and asks: "What will my EMI be?" You train a model on loans from the past, then let it answer for new ones.

Fill in the functions in `first_model.py`. In questions 1 to 3, `table` has the columns `principal` (the amount borrowed) and `amount_due` (the EMI).

1. `pick_features(table)`: return the feature `principal` as a table with one column.
2. `pick_label(table)`: return the label `amount_due` as a single column (a Series).
3. `train(table)`: make a `LinearRegression` model, fit it on the feature and the label, and return the model.
4. `predict_emi(model, principal)`: `principal` is one number, such as 80000. Return the predicted EMI, rounded to a whole number, as an `int`.
5. `predict_many(model, principals)`: `principals` is a list of numbers. Return a list with the predicted EMI for each, rounded to whole numbers, in the same order.
6. `bike_loans(loans, emis)`: these are the two real tables. Return a table with the columns `principal` and `amount_due`, one row for each bike loan with a `tenure_months` of 18. Take `amount_due` from EMI number 1.
7. `biggest_loan(model, budget)`: a customer can pay `budget` rupees a month. Try the loans 1000, 2000, 3000 and so on up to 150000. Return the biggest one whose predicted EMI, rounded, is not more than the budget. Return 0 if none fits.

## Test it

```bash
pytest ml/01_first_model
```

Only the first test runs at the start. When it passes, open `test_first_model.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `table["principal"]` is one column. `table[["principal"]]` is a table that happens to have one column. scikit-learn wants the second kind for features.
- `predict` always returns an array, even for one loan. Take the first value with `[0]`.
- For a new loan, build a small DataFrame with the same column name as in training.
- `range(1000, 151000, 1000)` gives the loans to try in question 7.
