"""Test a model on rows it has never seen. Look at README.md for the details."""
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split


# Q1
def split(table):
    """Return (train, test) with 20 percent of the rows in test."""
    pass


# Q2
def shared_rows(train, test):
    """Return how many rows are in both tables."""
    pass


# Q3
def average_error(actual, predicted):
    """Return the mean size of the errors, ignoring the sign."""
    pass


# Q4
def baseline_error(train, test, label):
    """Return the error on test when we always predict the mean label of train."""
    pass


# Q5
def report(train, test, features, label):
    """Return a dictionary with the errors: train, test and baseline."""
    pass


# Q6
def split_by_date(table, column, first_test_date):
    """Return (train, test): the past for training, the rest for testing."""
    pass


# Q7
def is_it_worth_it(train, test, features, label, smallest_gain):
    """Return (percent better than the baseline, True or False)."""
    pass
