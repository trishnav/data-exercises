"""Train a network that also works on new pictures. Look at README.md for the details of each question."""
import copy

import torch
from torch import nn


# Q1
def make_net(hidden, dropout):
    """784 inputs -> `hidden` neurons -> relu -> dropout -> 10 outputs. Use nn.Sequential."""
    return nn.Sequential(
        nn.Linear(784, hidden),
        nn.ReLU(),
        nn.Dropout(dropout),
        nn.Linear(hidden, 10),
    )


# Q2
def best_epoch(valid_losses):
    """Return the position of the lowest validation loss. The first epoch is 0."""
    return valid_losses.index(min(valid_losses))


# Q3
def diagnose(train_losses, valid_losses):
    """Return "not learning", "overfitting" or "keep going"."""
    if train_losses[-1] > 0.9 * train_losses[0]:
        return "not learning"
    if valid_losses[-1] > 1.1 * min(valid_losses):
        return "overfitting"
    return "keep going"


# Q4
def should_stop(valid_losses, patience):
    """Return True if the last `patience` epochs brought no new best validation loss."""
    return len(valid_losses) - 1 - best_epoch(valid_losses) >= patience


# Q5
def accuracy(model, X, y):
    """Return the share of right answers, with dropout switched off."""
    model.eval()
    with torch.no_grad():
        return (model(X).argmax(dim=1) == y).float().mean().item()


# Q6
def train_with_early_stopping(model, train_loader, X_valid, y_valid, max_epochs=50, patience=3, rate=0.001):
    """Train with Adam, stop early, and leave the best weights in the model. Return the validation losses."""
    optimizer = torch.optim.Adam(model.parameters(), lr=rate)
    loss_fn = nn.CrossEntropyLoss()
    valid_losses = []
    best_weights = None
    for _ in range(max_epochs):
        model.train()
        for X, y in train_loader:
            loss = loss_fn(model(X), y)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()

        model.eval()
        with torch.no_grad():
            valid_losses.append(loss_fn(model(X_valid), y_valid).item())
        if best_epoch(valid_losses) == len(valid_losses) - 1:
            best_weights = copy.deepcopy(model.state_dict())
        if should_stop(valid_losses, patience):
            break
    model.load_state_dict(best_weights)
    return valid_losses


# Q7
def save_weights(model, path):
    """Save the weights of the model, not the whole model."""
    torch.save(model.state_dict(), path)


def load_weights(model, path):
    """Load saved weights into the model, get it ready for predictions, and return it."""
    model.load_state_dict(torch.load(path, weights_only=True))
    model.eval()
    return model
