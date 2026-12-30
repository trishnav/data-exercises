# 04 Tensors

You move from NumPy to PyTorch, and PyTorch takes over the hard part: it works out the slopes. You check that it agrees with your own backpropagation, then fit a line to California house prices.

If you have not done so yet, run `pip install -r requirements-torch.txt` in the `data-exercises` folder first.

Fill in the functions in `tensors.py`.

1. `to_tensor(array)`: turn a NumPy array into a tensor with the type `torch.float32`.
2. `standardise(X)`: `X` is a tensor with one row per example. For each column, subtract its mean and divide by its standard deviation.
3. `choose_device()`: return the text `"cuda"` if PyTorch finds an NVIDIA GPU, `"mps"` if it finds the GPU of a Mac, and `"cpu"` if it finds neither. Check in this order.
4. `slope_at(function, value)`: return the slope of `function` at `value` as a plain Python number. Let autograd find it. `value` may be a whole number such as 3.
5. `tiny_gradients(x, y, w1, b1, w2, b2)`: the same tiny network and the same dictionary as in the backpropagation exercise, but now with autograd. All inputs are plain numbers, and so are the four slopes that you return.
6. `fit_line(x, y, steps=200, rate=0.1)`: `x` and `y` are tensors. Start with `w = 0` and `b = 0`. In each step, work out the mean of `(w * x + b - y)` squared, get the slopes with autograd, and move `w` and `b` by minus `rate` times the slope. Return `(w, b)` as plain numbers.
7. `price_of_income(houses)`: the table is `data/houses/california_houses.csv`. Standardise `median_income`, and put `median_house_value` in units of 100,000 dollars. Fit a line. By how many dollars does the price rise when the income is one standard deviation higher? Round to the nearest 100.

## Test it

```bash
pytest nn/04_tensors
```

Only the first test runs at the start. When it passes, open `test_tensors.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `torch.tensor(float(value), requires_grad=True)` makes a number that remembers what happens to it.
- After `loss.backward()`, the slope of `w` is in `w.grad`. `.item()` turns a tensor with one value into a plain number.
- In question 6, change `w` and `b` inside `with torch.no_grad():`, and set the slopes back to zero after each step.
- `round(41234, -2)` is 41200.
