"""A small convolutional network that reads digits. Look at README.md for the details of each question."""
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset


# Q1
def prepare(images):
    """Turn uint8 pictures (n, 28, 28) into a float32 tensor (n, 1, 28, 28) with values from 0 to 1."""
    return torch.tensor(images / 255, dtype=torch.float32).unsqueeze(1)


# Q2
def flat_size(side, blocks, channels):
    """How many numbers are left after `blocks` rounds of (convolution with padding, pooling by 2)?"""
    for _ in range(blocks):
        side = side // 2
    return side * side * channels


# Q3
def make_convnet(first=8, second=16):
    """Two blocks of 3x3 convolution, relu and pooling, then one linear layer with 10 outputs."""
    return nn.Sequential(
        nn.Conv2d(1, first, kernel_size=3, padding=1),
        nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Conv2d(first, second, kernel_size=3, padding=1),
        nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Flatten(),
        nn.Linear(flat_size(28, 2, second), 10),
    )


# Q4
def train(model, X, y, epochs=5, rate=0.003, batch_size=64):
    """Train the model with Adam and CrossEntropyLoss. Return the mean loss of the last epoch."""
    loader = DataLoader(TensorDataset(X, y), batch_size=batch_size, shuffle=True)
    optimizer = torch.optim.Adam(model.parameters(), lr=rate)
    loss_fn = nn.CrossEntropyLoss()
    model.train()
    for _ in range(epochs):
        losses = []
        for X_batch, y_batch in loader:
            loss = loss_fn(model(X_batch), y_batch)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            losses.append(loss.item())
    return sum(losses) / len(losses)


# Q5
def read_digits(model, X):
    """Return two tensors: the digit for each picture, and how sure the model is (its softmax share)."""
    model.eval()
    with torch.no_grad():
        shares = torch.softmax(model(X), dim=1)
    sure, digit = shares.max(dim=1)
    return digit, sure


# Q6
def most_confused(y, digit):
    """Return (true digit, predicted digit, how often) for the most common mistake."""
    counts = {}
    for real, read in zip(y.tolist(), digit.tolist()):
        if real != read:
            counts[(real, read)] = counts.get((real, read), 0) + 1
    if not counts:
        return None
    pair = max(counts, key=counts.get)
    return pair[0], pair[1], counts[pair]


# Q7
def send_to_human(y, digit, sure, cutoff):
    """People check every picture below the cutoff. Return the share they check, and the accuracy on the rest."""
    keep = sure >= cutoff
    checked = 1 - keep.float().mean().item()
    right = (digit[keep] == y[keep]).float().mean().item()
    return checked, right
