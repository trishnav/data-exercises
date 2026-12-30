# 02 Layers

You build a network with two layers in NumPy and send real pictures of handwritten digits through it. It can't read yet, because nobody has trained it. You measure how badly it guesses.

Fill in the functions in `layers.py`. `relu` is already there.

1. `count_parameters(sizes)`: `sizes` lists the number of inputs and then the number of neurons in each layer. `[784, 16, 10]` means 784 inputs, 16 hidden neurons and 10 outputs. Return how many weights and biases the network has. The list can be longer than three.
2. `layer(X, W, b)`: return the weighted sums of one layer. `X` has one row per example, `W` has one column per neuron, `b` has one bias per neuron. No activation here.
3. `softmax(Z)`: turn each row of scores into shares that add up to 1. It must also work for a score of 1000.
4. `forward(X, W1, b1, W2, b2)`: the first layer with `relu`, then the second layer with `softmax`. Return the shares.
5. `starting_weights(sizes, seed=0)`: `sizes` is as in question 1. Return a list with one tuple `(W, b)` for each layer. Draw the weights with `rng.normal(0, 0.01, size=...)`, from the generator `np.random.default_rng(seed)`. The biases are zeros.
6. `accuracy(P, y)`: `P` is what `forward` returns, `y` holds the right digit for each row. Return the share of rows where the biggest value is in the right column.
7. `cross_entropy(P, y)`: for each row, take the share that the right answer got. Return the mean of minus the logarithm of these shares.
8. `before_training(images, labels, hidden=16, seed=0)`: `images` has the shape (n, 28, 28) with whole numbers from 0 to 255. Flatten each picture to one row, divide by 255, and send all of them through a new network with `hidden` hidden neurons and 10 outputs. Return `{"accuracy": ..., "loss": ...}`.

## Test it

```bash
pytest nn/02_layers
```

Only the first test runs at the start. When it passes, open `test_layers.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- For question 3, first subtract the biggest score of each row. The shares stay the same, and `np.exp` never sees a huge number. You need `keepdims=True`.
- `sizes[i - 1]` and `sizes[i]` are the inputs and the neurons of layer `i`.
- `P[np.arange(len(y)), y]` takes one value from each row: the one in the column of the right answer.
- Ten equal shares of 0.1 give a loss of about 2.30. Your answer to question 8 should be close to that.
