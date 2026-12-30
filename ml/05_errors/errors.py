"""How wrong is the model, and where? Look at README.md for the details."""
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error


# Q1
def mae(actual, predicted):
    """Return the mean absolute error."""
    pass


# Q2
def rmse(actual, predicted):
    """Return the root mean squared error."""
    pass


# Q3
def r_squared(actual, predicted):
    """Return R squared, without scikit-learn."""
    pass


# Q4
def lean(actual, predicted):
    """Say if the model guesses too high or too low on average."""
    pass


# Q5
def share_within(actual, predicted, percent):
    """Return the percent of rows whose error is at most `percent` percent of the real value."""
    pass


# Q6
def scorecard(actual, predicted):
    """Return the three scores from scikit-learn in a dictionary."""
    pass


# Q7
def errors_by_group(groups, actual, predicted):
    """Return a table with the number of rows and the mae of each group, the worst group first."""
    pass


# Q8
def worst_group(groups, actual, predicted, smallest=100):
    """Return the name of the group with the largest mae, among groups with enough rows."""
    pass
