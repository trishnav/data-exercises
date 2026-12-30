"""Build a two-layer network and send pictures of digits through it. Look at README.md for the details."""
import numpy as np


def relu(z):
    """Given: the activation of the hidden layer."""
    return np.maximum(0, z)


# Q1
def count_parameters(sizes):
    """Return the number of weights and biases. [784, 16, 10] means 784 inputs, 16 hidden neurons, 10 outputs."""
    pass


# Q2
def layer(X, W, b):
    """Return the weighted sums of a whole layer, one row per example and one column per neuron."""
    pass


# Q3
def softmax(Z):
    """Turn each row of scores into shares that add up to 1."""
    pass


# Q4
def forward(X, W1, b1, W2, b2):
    """Hidden layer with relu, then output layer with softmax. Return the shares."""
    pass


# Q5
def starting_weights(sizes, seed=0):
    """Return a list with one (W, b) per layer: small random weights and zero biases."""
    pass


# Q6
def accuracy(P, y):
    """Return the share of rows where the biggest value in P is in the right column."""
    pass


# Q7
def cross_entropy(P, y):
    """Return the mean of -log(share given to the right answer)."""
    pass


# Q8
def before_training(images, labels, hidden=16, seed=0):
    """Send pictures through a new network. Return {"accuracy": ..., "loss": ...}."""
    pass
