# 06 Training that works

A network with 100,000 weights can learn 1,000 pictures by heart. That helps nobody. You teach it to stop at the right moment, keep its best weights, and save them in a file.

Fill in the functions in `training.py`.

1. `make_net(hidden, dropout)`: return an `nn.Sequential` with 784 inputs, a hidden layer with `hidden` neurons, relu, dropout with the share `dropout`, and 10 outputs. No softmax at the end.
2. `best_epoch(valid_losses)`: `valid_losses` is a list with one loss per epoch. Return the position of the lowest one, counted from 0. If two are equal, take the first.
3. `diagnose(train_losses, valid_losses)`: look at two loss curves and return one of three texts. Check in this order:
   - `"not learning"` if the last training loss is still more than 90% of the first one.
   - `"overfitting"` if the last validation loss is more than 10% above the lowest one.
   - `"keep going"` in all other cases.
4. `should_stop(valid_losses, patience)`: return `True` if the last `patience` epochs brought no new best validation loss, and `False` if not.
5. `accuracy(model, X, y)`: return the share of right answers as a plain number, with dropout switched off. `y` holds the right digits.
6. `train_with_early_stopping(model, train_loader, X_valid, y_valid, max_epochs=50, patience=3, rate=0.001)`: train with Adam and `nn.CrossEntropyLoss()`. After each epoch, note the validation loss. When it is the best so far, keep a copy of the weights. Stop when question 4 says so, or after `max_epochs`. Put the best weights back into the model, and return the list of validation losses.
7. `save_weights(model, path)` and `load_weights(model, path)`: save the `state_dict` of the model to a file. Load it again into another model of the same shape, with `weights_only=True`, switch that model to evaluation mode, and return it.

## Test it

```bash
pytest nn/06_training_well
```

Only the first test runs at the start. When it passes, open `test_training.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `losses.index(min(losses))` finds the first place of the smallest value.
- If the best epoch is number 4 and the last epoch is number 7, three epochs have passed without a new best.
- `model.state_dict()` changes while the model learns on. `copy.deepcopy(model.state_dict())` keeps the weights as they are now.
- `model.train()` belongs before the batches of every epoch, because the validation step switched the model to evaluation mode.
