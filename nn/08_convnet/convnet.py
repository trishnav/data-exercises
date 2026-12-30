"""A small convolutional network that reads digits. Look at README.md for the details of each question."""
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset


# Q1
def prepare(images):
    """Turn uint8 pictures (n, 28, 28) into a float32 tensor (n, 1, 28, 28) with values from 0 to 1."""
    pass


# Q2
def flat_size(side, blocks, channels):
    """How many numbers are left after `blocks` rounds of (convolution with padding, pooling by 2)?"""
    pass


# Q3
def make_convnet(first=8, second=16):
    """Two blocks of 3x3 convolution, relu and pooling, then one linear layer with 10 outputs."""
    pass


# Q4
def train(model, X, y, epochs=5, rate=0.003, batch_size=64):
    """Train the model with Adam and CrossEntropyLoss. Return the mean loss of the last epoch."""
    pass


# Q5
def read_digits(model, X):
    """Return two tensors: the digit for each picture, and how sure the model is (its softmax share)."""
    pass


# Q6
def most_confused(y, digit):
    """Return (true digit, predicted digit, how often) for the most common mistake."""
    pass


# Q7
def send_to_human(y, digit, sure, cutoff):
    """People check every picture below the cutoff. Return the share they check, and the accuracy on the rest."""
    pass
