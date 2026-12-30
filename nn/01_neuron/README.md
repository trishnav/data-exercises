# 01 One neuron

You build one artificial neuron from plain multiplication and addition. Then you give it weights that scikit-learn learned, and let it point at the EMIs of Luit Finance that are most likely to bounce.

Fill in the functions in `neuron.py`. `x` and `w` are NumPy arrays of the same length, `b` is one number.

1. `weighted_sum(x, w, b)`: multiply each input by its weight, add everything up, add the bias `b`, and return the total.
2. `sigmoid(z)`: return 1 / (1 + e to the power of -z). It must work for one number and for a whole array.
3. `relu(z)`: return 0 where `z` is negative, and `z` itself everywhere else. It must also work for one number and for an array.
4. `neuron(x, w, b, activation)`: `activation` is a function, such as `relu`. Work out the weighted sum, pass it to that function, and return the result.
5. `neuron_on_table(X, w, b)`: `X` is a table with one example in each row. Return an array with one sigmoid output per row. Don't use a loop.
6. `borrow_weights(X, y)`: fit scikit-learn's `LogisticRegression(max_iter=1000)` and return a tuple `(w, b)`: an array with one weight per input, and one single number for the bias.
7. `exactly_one(a, b)`: `a` and `b` are 0 or 1. Return 1 if exactly one of them is 1, and 0 if not. Build it from three neurons with the step function, as in the lesson.
8. `riskiest(emis, how_many)`: the table is `data/luit/emi_features.csv`. Use the columns `past_bounces`, `bounced_last` and `emi_to_income`, in this order, as inputs, and `bounced` as the answer. Borrow the weights, work out the chance for every row with your own neuron, and return a list with the `emi_id` of the `how_many` rows with the highest chance, highest first. We use the same rows to learn and to rank here, because we only want to see the neuron at work. For an honest score you would need a test set.

## Test it

```bash
pytest nn/01_neuron
```

Only the first test runs at the start. When it passes, open `test_neuron.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- `np.maximum(0, z)` compares every value with 0. `np.max` does something else.
- `X @ w` gives one weighted sum per row.
- `model.coef_` is a table with one row, and `model.intercept_` is an array with one value. Take the first element of each.
- In question 7, one neuron answers "is at least one of them on?" and another "are both on?". The third neuron combines the two answers.
