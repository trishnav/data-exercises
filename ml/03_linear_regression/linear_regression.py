"""Fit a straight line by hand, then let scikit-learn fit bigger ones. Look at README.md for the details."""
import pandas as pd
from sklearn.linear_model import LinearRegression


# Q1
def predict(x, weight, bias):
    """Return the predictions of the line for all values of x."""
    pass


# Q2
def residuals(actual, predicted):
    """Return actual minus predicted for every row."""
    pass


# Q3
def fit_line(x, y):
    """Return (weight, bias) of the line with the smallest mean squared error, without scikit-learn."""
    pass


# Q4
def fit_model(table, features, label):
    """Return a LinearRegression model, trained on the columns in the list `features`."""
    pass


# Q5
def read_weights(model, features):
    """Return a dictionary with the weight of each feature, and the bias."""
    pass


# Q6
def effect(model, area, column, amount):
    """Return how much the prediction changes when one column goes up by `amount`."""
    pass


# Q7
def cheapest_for_their_income(table, features, label, n=5):
    """Return the n rows whose real price lies furthest below the prediction."""
    pass
