"""Train a network on house prices. Look at README.md for the details of each question."""
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset


# Q1
class HouseNet(nn.Module):
    """inputs -> `hidden` neurons with relu -> 1 output."""

    def __init__(self, inputs, hidden):
        super().__init__()
        self.first = nn.Linear(inputs, hidden)
        self.second = nn.Linear(hidden, 1)

    def forward(self, X):
        return self.second(torch.relu(self.first(X)))


# Q2
def count_parameters(model):
    """Return how many numbers the model can learn."""
    return sum(p.numel() for p in model.parameters())


# Q3
def make_loader(X, y, batch_size, shuffle):
    """Return a DataLoader that hands out (X, y) in batches."""
    return DataLoader(TensorDataset(X, y), batch_size=batch_size, shuffle=shuffle)


# Q4
def train_one_epoch(model, loader, loss_fn, optimizer):
    """Go through the loader once and update the model after each batch. Return the mean of the batch losses."""
    model.train()
    losses = []
    for X, y in loader:
        loss = loss_fn(model(X), y)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        losses.append(loss.item())
    return sum(losses) / len(losses)


# Q5
def evaluate(model, X, y, loss_fn):
    """Return the loss on (X, y) as a plain number, without learning anything."""
    model.eval()
    with torch.no_grad():
        return loss_fn(model(X), y).item()


# Q6
def fit(model, X_train, y_train, X_valid, y_valid, epochs, rate=0.05, batch_size=64):
    """Train with SGD and MSELoss. Return {"train": [...], "valid": [...]} with one loss per epoch."""
    loader = make_loader(X_train, y_train, batch_size, shuffle=True)
    optimizer = torch.optim.SGD(model.parameters(), lr=rate)
    loss_fn = nn.MSELoss()
    history = {"train": [], "valid": []}
    for _ in range(epochs):
        history["train"].append(train_one_epoch(model, loader, loss_fn, optimizer))
        history["valid"].append(evaluate(model, X_valid, y_valid, loss_fn))
    return history


# Q7
def typical_miss(model, X, y):
    """The prices in y are in units of 100,000 dollars. Return the mean absolute error in dollars."""
    model.eval()
    with torch.no_grad():
        return (model(X) - y).abs().mean().item() * 100_000
