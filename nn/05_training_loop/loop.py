"""Train a network on house prices. Look at README.md for the details of each question."""
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset


# Q1
class HouseNet(nn.Module):
    """inputs -> `hidden` neurons with relu -> 1 output."""

    def __init__(self, inputs, hidden):
        pass

    def forward(self, X):
        pass


# Q2
def count_parameters(model):
    """Return how many numbers the model can learn."""
    pass


# Q3
def make_loader(X, y, batch_size, shuffle):
    """Return a DataLoader that hands out (X, y) in batches."""
    pass


# Q4
def train_one_epoch(model, loader, loss_fn, optimizer):
    """Go through the loader once and update the model after each batch. Return the mean of the batch losses."""
    pass


# Q5
def evaluate(model, X, y, loss_fn):
    """Return the loss on (X, y) as a plain number, without learning anything."""
    pass


# Q6
def fit(model, X_train, y_train, X_valid, y_valid, epochs, rate=0.05, batch_size=64):
    """Train with SGD and MSELoss. Return {"train": [...], "valid": [...]} with one loss per epoch."""
    pass


# Q7
def typical_miss(model, X, y):
    """The prices in y are in units of 100,000 dollars. Return the mean absolute error in dollars."""
    pass
