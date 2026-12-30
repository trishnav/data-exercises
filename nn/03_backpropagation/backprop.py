"""Backpropagation by hand, then a network that learns. Look at README.md for the details of each question."""
import numpy as np


def relu(z):
    """Given."""
    return np.maximum(0, z)


def softmax(Z):
    """Given."""
    E = np.exp(Z - Z.max(axis=1, keepdims=True))
    return E / E.sum(axis=1, keepdims=True)


# Q1
def tiny_gradients(x, y, w1, b1, w2, b2):
    """The tiny network of the lesson. Return the four slopes as {"w1": ..., "b1": ..., "w2": ..., "b2": ...}."""
    pass


# Q2
def numerical_gradient(loss_of, w, step=1e-5):
    """Nudge each weight of the 1-D array w up and down. Return an array with one slope per weight."""
    pass


# Q3
def one_hot(y, classes):
    """Return a table with one row per label: 1 in the column of the label, 0 elsewhere."""
    pass


# Q4
def backward(X, y, W1, b1, W2, b2):
    """Forward pass, then backward pass. Return the slopes (dW1, db1, dW2, db2) of the mean cross-entropy."""
    pass


# Q5
def train(X, y, classes, hidden=32, steps=300, rate=0.5, seed=0):
    """Gradient descent on all rows at once. Return the trained (W1, b1, W2, b2)."""
    pass


# Q6
def predict(X, weights):
    """Return the class with the biggest score for each row. `weights` is what train() returned."""
    pass


# Q7
def digit_accuracy(train_images, train_labels, test_images, test_labels):
    """Train on the first pictures, and return the share of the other pictures that you read correctly."""
    pass
