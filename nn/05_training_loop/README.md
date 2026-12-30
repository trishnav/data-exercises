# 05 The training loop

You write the loop that trains almost every neural network in the world, and use it to predict house prices in California. Your network has to beat a straight line.

Fill in the class and the functions in `loop.py`.

1. `HouseNet(inputs, hidden)`: a class based on `nn.Module`. In `__init__`, make two `nn.Linear` layers: from `inputs` to `hidden`, and from `hidden` to 1. In `forward`, send `X` through the first layer, `relu`, and the second layer, and return the result.
2. `count_parameters(model)`: return how many numbers the model can learn, weights and biases together. It must work for any model.
3. `make_loader(X, y, batch_size, shuffle)`: return a `DataLoader` that hands out `(X, y)` in batches.
4. `train_one_epoch(model, loader, loss_fn, optimizer)`: put the model in training mode, go through the loader once, and do the five lines for each batch. Return the mean of the losses of all batches as a plain number.
5. `evaluate(model, X, y, loss_fn)`: put the model in evaluation mode and return the loss on `X` and `y` as a plain number. Nothing may be learned here, and no slopes worked out.
6. `fit(model, X_train, y_train, X_valid, y_valid, epochs, rate=0.05, batch_size=64)`: train with `torch.optim.SGD` and `nn.MSELoss()`, on shuffled batches. After each epoch, note the training loss from question 4 and the validation loss from question 5. Return `{"train": [...], "valid": [...]}`.
7. `typical_miss(model, X, y)`: `y` holds prices in units of 100,000 dollars. Return the mean absolute error of the model in dollars.

## Test it

```bash
pytest nn/05_training_loop
```

Only the first test runs at the start. When it passes, open `test_loop.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `super().__init__()` must be the first line in `__init__`. The layers go into `self`, so that `forward` can find them.
- `p.numel()` is the number of values in one tensor of parameters.
- The five lines: predict and measure, clear the old slopes, backward, step. If the loss doesn't move, compare your loop with the lesson line by line.
- `fit` needs only the functions you already have.
