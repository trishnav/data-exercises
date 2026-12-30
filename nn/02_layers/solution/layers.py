"""Build a two-layer network and send pictures of digits through it. Look at README.md for the details."""
import numpy as np


def relu(z):
    """Given: the activation of the hidden layer."""
    return np.maximum(0, z)


# Q1
def count_parameters(sizes):
    """Return the number of weights and biases. [784, 16, 10] means 784 inputs, 16 hidden neurons, 10 outputs."""
    total = 0
    for i in range(1, len(sizes)):
        total += sizes[i] * (sizes[i - 1] + 1)
    return total


# Q2
def layer(X, W, b):
    """Return the weighted sums of a whole layer, one row per example and one column per neuron."""
    return X @ W + b


# Q3
def softmax(Z):
    """Turn each row of scores into shares that add up to 1."""
    Z = Z - Z.max(axis=1, keepdims=True)
    E = np.exp(Z)
    return E / E.sum(axis=1, keepdims=True)


# Q4
def forward(X, W1, b1, W2, b2):
    """Hidden layer with relu, then output layer with softmax. Return the shares."""
    H = relu(layer(X, W1, b1))
    return softmax(layer(H, W2, b2))


# Q5
def starting_weights(sizes, seed=0):
    """Return a list with one (W, b) per layer: small random weights and zero biases."""
    rng = np.random.default_rng(seed)
    weights = []
    for i in range(1, len(sizes)):
        W = rng.normal(0, 0.01, size=(sizes[i - 1], sizes[i]))
        weights.append((W, np.zeros(sizes[i])))
    return weights


# Q6
def accuracy(P, y):
    """Return the share of rows where the biggest value in P is in the right column."""
    return (P.argmax(axis=1) == y).mean()


# Q7
def cross_entropy(P, y):
    """Return the mean of -log(share given to the right answer)."""
    right = P[np.arange(len(y)), y]
    return -np.log(right).mean()


# Q8
def before_training(images, labels, hidden=16, seed=0):
    """Send pictures through a new network. Return {"accuracy": ..., "loss": ...}."""
    X = images.reshape(len(images), -1) / 255
    (W1, b1), (W2, b2) = starting_weights([X.shape[1], hidden, 10], seed)
    P = forward(X, W1, b1, W2, b2)
    return {"accuracy": accuracy(P, labels), "loss": cross_entropy(P, labels)}
