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
    z = w1 * x + b1
    h = max(0, z)
    p = w2 * h + b2

    dp = 2 * (p - y)
    dh = dp * w2
    dz = dh if z > 0 else 0
    return {"w1": dz * x, "b1": dz, "w2": dp * h, "b2": dp}


# Q2
def numerical_gradient(loss_of, w, step=1e-5):
    """Nudge each weight of the 1-D array w up and down. Return an array with one slope per weight."""
    slopes = np.zeros(len(w))
    for i in range(len(w)):
        up, down = w.copy(), w.copy()
        up[i] += step
        down[i] -= step
        slopes[i] = (loss_of(up) - loss_of(down)) / (2 * step)
    return slopes


# Q3
def one_hot(y, classes):
    """Return a table with one row per label: 1 in the column of the label, 0 elsewhere."""
    table = np.zeros((len(y), classes))
    table[np.arange(len(y)), y] = 1
    return table


# Q4
def backward(X, y, W1, b1, W2, b2):
    """Forward pass, then backward pass. Return the slopes (dW1, db1, dW2, db2) of the mean cross-entropy."""
    Z = X @ W1 + b1
    H = relu(Z)
    P = softmax(H @ W2 + b2)

    out = (P - one_hot(y, P.shape[1])) / len(y)
    dW2 = H.T @ out
    db2 = out.sum(axis=0)
    hidden = (out @ W2.T) * (Z > 0)
    dW1 = X.T @ hidden
    db1 = hidden.sum(axis=0)
    return dW1, db1, dW2, db2


# Q5
def train(X, y, classes, hidden=32, steps=300, rate=0.5, seed=0):
    """Gradient descent on all rows at once. Return the trained (W1, b1, W2, b2)."""
    rng = np.random.default_rng(seed)
    W1, b1 = rng.normal(0, 0.1, size=(X.shape[1], hidden)), np.zeros(hidden)
    W2, b2 = rng.normal(0, 0.1, size=(hidden, classes)), np.zeros(classes)
    for _ in range(steps):
        dW1, db1, dW2, db2 = backward(X, y, W1, b1, W2, b2)
        W1 = W1 - rate * dW1
        b1 = b1 - rate * db1
        W2 = W2 - rate * dW2
        b2 = b2 - rate * db2
    return W1, b1, W2, b2


# Q6
def predict(X, weights):
    """Return the class with the biggest score for each row. `weights` is what train() returned."""
    W1, b1, W2, b2 = weights
    return (relu(X @ W1 + b1) @ W2 + b2).argmax(axis=1)


# Q7
def digit_accuracy(train_images, train_labels, test_images, test_labels):
    """Train on the first pictures, and return the share of the other pictures that you read correctly."""
    X = train_images.reshape(len(train_images), -1) / 255
    X_test = test_images.reshape(len(test_images), -1) / 255
    weights = train(X, train_labels, 10)
    return (predict(X_test, weights) == test_labels).mean()
