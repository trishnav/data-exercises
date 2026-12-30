"""Let a line find its own weight and bias. Look at README.md for the details."""
import numpy as np


# Q1
def gradient_one(x, y, weight):
    """Return the slope of the mean squared error for the line weight * x."""
    error = weight * x - y
    return 2 * (x * error).mean()


# Q2
def one_step(x, y, weight, rate):
    """Return the weight after one step downhill."""
    return weight - rate * gradient_one(x, y, weight)


# Q3
def walk(x, y, rate, steps):
    """Start at weight 0 and return a list with the weight after each step."""
    weight, history = 0, []
    for _ in range(steps):
        weight = one_step(x, y, weight, rate)
        history.append(weight)
    return history


# Q4
def gradients(x, y, weight, bias):
    """Return the two slopes: one for the weight and one for the bias."""
    error = weight * x + bias - y
    return 2 * (x * error).mean(), 2 * error.mean()


# Q5
def descend(x, y, rate, steps):
    """Start at weight 0 and bias 0, and return (weight, bias) after all steps."""
    weight, bias = 0, 0
    for _ in range(steps):
        by_weight, by_bias = gradients(x, y, weight, bias)
        weight = weight - rate * by_weight
        bias = bias - rate * by_bias
    return weight, bias


# Q6
def scale(x):
    """Return the scaled values, the mean and the standard deviation."""
    mean, spread = x.mean(), x.std()
    return (x - mean) / spread, mean, spread


# Q7
def fit(x, y, rate=0.1, steps=200):
    """Scale x, run gradient descent, and return (weight, bias) for the original x."""
    scaled, mean, spread = scale(x)
    weight, bias = descend(scaled, y, rate, steps)
    return weight / spread, bias - weight * mean / spread


# Q8
def verdict(x, y, rate, steps=20):
    """Say what a learning rate does: explodes, too slow or good."""
    def error(weight):
        return ((weight * x - y) ** 2).mean()

    start, end = error(0), error(walk(x, y, rate, steps)[-1])
    if end > start:
        return "explodes"
    if end > start / 2:
        return "too slow"
    return "good"
