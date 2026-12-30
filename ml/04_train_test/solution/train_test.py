"""Test a model on rows it has never seen. Look at README.md for the details."""
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split


# Q1
def split(table):
    """Return (train, test) with 20 percent of the rows in test."""
    return train_test_split(table, test_size=0.2, random_state=42)


# Q2
def shared_rows(train, test):
    """Return how many rows are in both tables."""
    return int(train.index.isin(test.index).sum())


# Q3
def average_error(actual, predicted):
    """Return the mean size of the errors, ignoring the sign."""
    return np.abs(actual - predicted).mean()


# Q4
def baseline_error(train, test, label):
    """Return the error on test when we always predict the mean label of train."""
    return average_error(test[label], train[label].mean())


# Q5
def report(train, test, features, label):
    """Return a dictionary with the errors: train, test and baseline."""
    model = LinearRegression().fit(train[features], train[label])
    return {
        "train": round(average_error(train[label], model.predict(train[features]))),
        "test": round(average_error(test[label], model.predict(test[features]))),
        "baseline": round(baseline_error(train, test, label)),
    }


# Q6
def split_by_date(table, column, first_test_date):
    """Return (train, test): the past for training, the rest for testing."""
    past = table[column] < first_test_date
    return table[past], table[~past]


# Q7
def is_it_worth_it(train, test, features, label, smallest_gain):
    """Return (percent better than the baseline, True or False)."""
    errors = report(train, test, features, label)
    gain = round((errors["baseline"] - errors["test"]) / errors["baseline"] * 100, 1)
    return gain, gain >= smallest_gain
