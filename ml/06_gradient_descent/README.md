# 06 Gradient descent

scikit-learn found the line through the house prices in one call. Here you build the engine that learns step by step, the same one that trains neural networks later in this path. At the end, your line and the line of scikit-learn must be the same.

Fill in the functions in `gradient_descent.py`. `x` and `y` are NumPy arrays.

1. `gradient_one(x, y, weight)`: the line is `weight * x`, with no bias. Return the gradient of the mean squared error at this weight.
2. `one_step(x, y, weight, rate)`: return the new weight after one step of gradient descent.
3. `walk(x, y, rate, steps)`: start at weight 0. Return a list with the weight after each step.
4. `gradients(x, y, weight, bias)`: now the line is `weight * x + bias`. Return two gradients, first for the weight, then for the bias.
5. `descend(x, y, rate, steps)`: start with weight 0 and bias 0. Return the weight and the bias after all steps.
6. `scale(x)`: return three things: the scaled array (minus the mean, divided by the standard deviation), the mean, and the standard deviation.
7. `fit(x, y, rate=0.1, steps=200)`: scale `x`, run `descend` on the scaled values, and then change the result back, so that the weight and the bias work with the original `x`. Return both.
8. `verdict(x, y, rate, steps=20)`: walk with question 3 and compare the mean squared error at the end with the error at weight 0. Return `"explodes"` if it is bigger than at the start, `"too slow"` if it is still more than half of the start, and `"good"` otherwise.

## Test it

```bash
pytest ml/06_gradient_descent
```

Only the first test runs at the start. When it passes, open `test_gradient_descent.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- The gradient for the weight has `x` in it. The gradient for the bias does not. Everything else is the same.
- In question 5, work out both gradients with the old weight and bias, and only then change the two.
- For question 7, write `w * (x - mean) / spread + b` on paper and collect what is multiplied by `x`. The rest is the new bias.
- `walk(...)[-1]` is the last weight.
