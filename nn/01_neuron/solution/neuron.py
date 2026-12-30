"""Build one neuron, then use it on real EMIs. Look at README.md for the details of each question."""
import numpy as np
from sklearn.linear_model import LogisticRegression


# Q1
def weighted_sum(x, w, b):
    """Return the weighted sum z of one row of inputs."""
    return np.dot(x, w) + b


# Q2
def sigmoid(z):
    """Squeeze z into a number between 0 and 1. z is one number or an array."""
    return 1 / (1 + np.exp(-z))


# Q3
def relu(z):
    """Return 0 for negative values of z and z itself for the rest. z is one number or an array."""
    return np.maximum(0, z)


# Q4
def neuron(x, w, b, activation):
    """Return the output of one neuron. `activation` is a function such as relu."""
    return activation(weighted_sum(x, w, b))


# Q5
def neuron_on_table(X, w, b):
    """X has one row per example. Return one sigmoid output per row, without a loop."""
    return sigmoid(X @ w + b)


# Q6
def borrow_weights(X, y):
    """Fit LogisticRegression(max_iter=1000) and return its weights and bias as (w, b)."""
    model = LogisticRegression(max_iter=1000)
    model.fit(X, y)
    return model.coef_[0], model.intercept_[0]


# Q7
def exactly_one(a, b):
    """Return 1 if exactly one of a and b is 1, else 0. Use three neurons and the step function."""
    def step(z):
        return 1 if z > 0 else 0

    x = np.array([a, b])
    at_least_one = neuron(x, np.array([1, 1]), -0.5, step)
    both = neuron(x, np.array([1, 1]), -1.5, step)
    return neuron(np.array([at_least_one, both]), np.array([1, -2]), -0.5, step)


# Q8
def riskiest(emis, how_many):
    """Return the emi_id of the EMIs that your neuron finds most likely to bounce, highest first."""
    X = emis[["past_bounces", "bounced_last", "emi_to_income"]].to_numpy()
    w, b = borrow_weights(X, emis["bounced"])
    scored = emis.assign(chance=neuron_on_table(X, w, b))
    return scored.sort_values("chance", ascending=False)["emi_id"].head(how_many).tolist()
