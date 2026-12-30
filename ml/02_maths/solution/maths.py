"""The small set of maths that machine learning needs. Look at README.md for the details."""
import numpy as np


# Q1
def line(x, weight, bias):
    """Return the height of the line at x."""
    return weight * x + bias


# Q2
def slope(x1, y1, x2, y2):
    """Return the slope of the line through two points."""
    return (y2 - y1) / (x2 - x1)


# Q3
def slope_at(function, x, step=0.001):
    """Return about how steep the function is at x."""
    return (function(x + step) - function(x - step)) / (2 * step)


# Q4
def dot(a, b):
    """Return the dot product of two vectors, without np.dot and without @."""
    total = 0
    for first, second in zip(a, b):
        total += first * second
    return total


# Q5
def predict_all(table, weights, bias):
    """Return one prediction for each row of the table."""
    return np.array(table) @ np.array(weights) + bias


# Q6
def mean_squared_error(actual, predicted):
    """Return the mean of the squared errors."""
    errors = np.array(predicted) - np.array(actual)
    return (errors ** 2).mean()


# Q7
def best_line(x, y, lines):
    """Return the (weight, bias) from the list that fits the points best."""
    return min(lines, key=lambda pair: mean_squared_error(y, line(x, pair[0], pair[1])))
