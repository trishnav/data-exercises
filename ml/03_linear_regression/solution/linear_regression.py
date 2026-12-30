"""Fit a straight line by hand, then let scikit-learn fit bigger ones. Look at README.md for the details."""
import pandas as pd
from sklearn.linear_model import LinearRegression


# Q1
def predict(x, weight, bias):
    """Return the predictions of the line for all values of x."""
    return weight * x + bias


# Q2
def residuals(actual, predicted):
    """Return actual minus predicted for every row."""
    return actual - predicted


# Q3
def fit_line(x, y):
    """Return (weight, bias) of the line with the smallest mean squared error, without scikit-learn."""
    from_mean = x - x.mean()
    weight = (from_mean * (y - y.mean())).sum() / (from_mean ** 2).sum()
    bias = y.mean() - weight * x.mean()
    return weight, bias


# Q4
def fit_model(table, features, label):
    """Return a LinearRegression model, trained on the columns in the list `features`."""
    return LinearRegression().fit(table[features], table[label])


# Q5
def read_weights(model, features):
    """Return a dictionary with the weight of each feature, and the bias."""
    weights = {name: round(float(w), 2) for name, w in zip(features, model.coef_)}
    weights["bias"] = round(float(model.intercept_), 2)
    return weights


# Q6
def effect(model, area, column, amount):
    """Return how much the prediction changes when one column goes up by `amount`."""
    changed = area.copy()
    changed[column] = changed[column] + amount
    return round(float(model.predict(changed)[0] - model.predict(area)[0]), 2)


# Q7
def cheapest_for_their_income(table, features, label, n=5):
    """Return the n rows whose real price lies furthest below the prediction."""
    model = fit_model(table, features, label)
    out = table.copy()
    out["residual"] = residuals(table[label], model.predict(table[features]))
    return out.sort_values("residual").head(n)
