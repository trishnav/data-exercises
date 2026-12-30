"""Let a line find its own weight and bias. Look at README.md for the details."""
import numpy as np


# Q1
def gradient_one(x, y, weight):
    """Return the slope of the mean squared error for the line weight * x."""
    pass


# Q2
def one_step(x, y, weight, rate):
    """Return the weight after one step downhill."""
    pass


# Q3
def walk(x, y, rate, steps):
    """Start at weight 0 and return a list with the weight after each step."""
    pass


# Q4
def gradients(x, y, weight, bias):
    """Return the two slopes: one for the weight and one for the bias."""
    pass


# Q5
def descend(x, y, rate, steps):
    """Start at weight 0 and bias 0, and return (weight, bias) after all steps."""
    pass


# Q6
def scale(x):
    """Return the scaled values, the mean and the standard deviation."""
    pass


# Q7
def fit(x, y, rate=0.1, steps=200):
    """Scale x, run gradient descent, and return (weight, bias) for the original x."""
    pass


# Q8
def verdict(x, y, rate, steps=20):
    """Say what a learning rate does: explodes, too slow or good."""
    pass
