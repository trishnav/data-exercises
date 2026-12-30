"""First steps with PyTorch. Look at README.md for the details of each question."""
import torch


# Q1
def to_tensor(array):
    """Turn a NumPy array into a tensor of 32-bit decimal numbers (torch.float32)."""
    pass


# Q2
def standardise(X):
    """Subtract the mean of each column of the tensor X and divide by its standard deviation."""
    pass


# Q3
def choose_device():
    """Return "cuda" if there is one, else "mps" if there is one, else "cpu"."""
    pass


# Q4
def slope_at(function, value):
    """Return the slope of `function` at `value` as a plain number. Let autograd do the work."""
    pass


# Q5
def tiny_gradients(x, y, w1, b1, w2, b2):
    """The tiny network from the Backpropagation lesson. Same dictionary as there, but use autograd."""
    pass


# Q6
def fit_line(x, y, steps=200, rate=0.1):
    """Fit y = w * x + b with gradient descent and autograd. Return (w, b) as plain numbers."""
    pass


# Q7
def price_of_income(houses):
    """How many dollars more do homes cost where the income is one standard deviation higher? Round to 100."""
    pass
