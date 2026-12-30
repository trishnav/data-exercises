"""Build one neuron, then use it on real EMIs. Look at README.md for the details of each question."""
import numpy as np
from sklearn.linear_model import LogisticRegression


# Q1
def weighted_sum(x, w, b):
    """Return the weighted sum z of one row of inputs."""
    pass


# Q2
def sigmoid(z):
    """Squeeze z into a number between 0 and 1. z is one number or an array."""
    pass


# Q3
def relu(z):
    """Return 0 for negative values of z and z itself for the rest. z is one number or an array."""
    pass


# Q4
def neuron(x, w, b, activation):
    """Return the output of one neuron. `activation` is a function such as relu."""
    pass


# Q5
def neuron_on_table(X, w, b):
    """X has one row per example. Return one sigmoid output per row, without a loop."""
    pass


# Q6
def borrow_weights(X, y):
    """Fit LogisticRegression(max_iter=1000) and return its weights and bias as (w, b)."""
    pass


# Q7
def exactly_one(a, b):
    """Return 1 if exactly one of a and b is 1, else 0. Use three neurons and the step function."""
    pass


# Q8
def riskiest(emis, how_many):
    """Return the emi_id of the EMIs that your neuron finds most likely to bounce, highest first."""
    pass
