# 03 Backpropagation

You find out who is to blame for a mistake, first in a network with two neurons and then in a real one. At the end, a network made of nothing but NumPy reads handwritten digits.

Fill in the functions in `backprop.py`. `relu` and `softmax` are already there.

1. `tiny_gradients(x, y, w1, b1, w2, b2)`: the tiny network of the lesson: `h = relu(w1 * x + b1)`, `p = w2 * h + b2`, and the loss is `(p - y)` squared. Return the four slopes of the loss as `{"w1": ..., "b1": ..., "w2": ..., "b2": ...}`. If the sum inside `relu` is 0 or negative, no blame passes through.
2. `numerical_gradient(loss_of, w, step=1e-5)`: `w` is an array with one number per weight, and `loss_of(w)` returns the loss. For each weight, move it up by `step` and down by `step`, and divide the difference of the two losses by `2 * step`. Return an array with one slope per weight. Leave `w` as it was.
3. `one_hot(y, classes)`: return a table with one row per label and `classes` columns: 1 in the column of the label and 0 everywhere else.
4. `backward(X, y, W1, b1, W2, b2)`: do the forward pass (`relu`, then `softmax`), then the backward pass of the lesson. Return `(dW1, db1, dW2, db2)`, the slopes of the mean cross-entropy. The test compares them with slopes found by nudging.
5. `train(X, y, classes, hidden=32, steps=300, rate=0.5, seed=0)`: make the generator with `np.random.default_rng(seed)`. Draw `W1` and then `W2` with `rng.normal(0, 0.1, size=...)`, and start both biases at zero. Then, `steps` times, get the slopes for all rows and subtract `rate` times the slope from each weight and bias. Return the tuple `(W1, b1, W2, b2)`.
6. `predict(X, weights)`: `weights` is the tuple from question 5. Return the class with the biggest score for each row.
7. `digit_accuracy(train_images, train_labels, test_images, test_labels)`: the pictures have the shape (n, 28, 28) and values from 0 to 255. Flatten them, divide by 255, train on the first set with the standard settings and 10 classes, and return the share of the second set that your network reads correctly.

## Test it

```bash
pytest nn/03_backpropagation
```

Only the first test runs at the start. When it passes, open `test_backprop.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- Work question 1 out on paper with the numbers of the lesson first. Then replace the numbers with names.
- In question 2, use `w.copy()` before you change anything.
- In question 4, write the shape next to each line. A slope always has the same shape as the weights it belongs to.
- If `dW2` is right and `dW1` is wrong, look at the step back through `relu`: multiply by `(Z > 0)`.
