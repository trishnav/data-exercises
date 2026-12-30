"""First steps with PyTorch. Look at README.md for the details of each question."""
import torch


# Q1
def to_tensor(array):
    """Turn a NumPy array into a tensor of 32-bit decimal numbers (torch.float32)."""
    return torch.tensor(array, dtype=torch.float32)


# Q2
def standardise(X):
    """Subtract the mean of each column of the tensor X and divide by its standard deviation."""
    return (X - X.mean(dim=0)) / X.std(dim=0)


# Q3
def choose_device():
    """Return "cuda" if there is one, else "mps" if there is one, else "cpu"."""
    if torch.cuda.is_available():
        return "cuda"
    if torch.backends.mps.is_available():
        return "mps"
    return "cpu"


# Q4
def slope_at(function, value):
    """Return the slope of `function` at `value` as a plain number. Let autograd do the work."""
    w = torch.tensor(float(value), requires_grad=True)
    function(w).backward()
    return w.grad.item()


# Q5
def tiny_gradients(x, y, w1, b1, w2, b2):
    """The tiny network from the Backpropagation lesson. Same dictionary as there, but use autograd."""
    w1 = torch.tensor(float(w1), requires_grad=True)
    b1 = torch.tensor(float(b1), requires_grad=True)
    w2 = torch.tensor(float(w2), requires_grad=True)
    b2 = torch.tensor(float(b2), requires_grad=True)
    p = w2 * torch.relu(w1 * x + b1) + b2
    loss = (p - y) ** 2
    loss.backward()
    return {"w1": w1.grad.item(), "b1": b1.grad.item(), "w2": w2.grad.item(), "b2": b2.grad.item()}


# Q6
def fit_line(x, y, steps=200, rate=0.1):
    """Fit y = w * x + b with gradient descent and autograd. Return (w, b) as plain numbers."""
    w = torch.tensor(0.0, requires_grad=True)
    b = torch.tensor(0.0, requires_grad=True)
    for _ in range(steps):
        loss = ((w * x + b - y) ** 2).mean()
        loss.backward()
        with torch.no_grad():
            w -= rate * w.grad
            b -= rate * b.grad
        w.grad.zero_()
        b.grad.zero_()
    return w.item(), b.item()


# Q7
def price_of_income(houses):
    """How many dollars more do homes cost where the income is one standard deviation higher? Round to 100."""
    income = standardise(to_tensor(houses["median_income"].to_numpy()))
    price = to_tensor(houses["median_house_value"].to_numpy()) / 100_000
    w, _ = fit_line(income, price)
    return round(w * 100_000, -2)
