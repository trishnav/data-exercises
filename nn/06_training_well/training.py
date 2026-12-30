"""Train a network that also works on new pictures. Look at README.md for the details of each question."""
import copy

import torch
from torch import nn


# Q1
def make_net(hidden, dropout):
    """784 inputs -> `hidden` neurons -> relu -> dropout -> 10 outputs. Use nn.Sequential."""
    pass


# Q2
def best_epoch(valid_losses):
    """Return the position of the lowest validation loss. The first epoch is 0."""
    pass


# Q3
def diagnose(train_losses, valid_losses):
    """Return "not learning", "overfitting" or "keep going"."""
    pass


# Q4
def should_stop(valid_losses, patience):
    """Return True if the last `patience` epochs brought no new best validation loss."""
    pass


# Q5
def accuracy(model, X, y):
    """Return the share of right answers, with dropout switched off."""
    pass


# Q6
def train_with_early_stopping(model, train_loader, X_valid, y_valid, max_epochs=50, patience=3, rate=0.001):
    """Train with Adam, stop early, and leave the best weights in the model. Return the validation losses."""
    pass


# Q7
def save_weights(model, path):
    """Save the weights of the model, not the whole model."""
    pass


def load_weights(model, path):
    """Load saved weights into the model, get it ready for predictions, and return it."""
    pass
