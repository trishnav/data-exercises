"""Eight interview tasks, from scratch. README.md has the details of each question."""
import numpy as np


# Q1
def precision_recall(y, guess):
    """Return (precision, recall) for two lists of 0 and 1."""
    pass


# Q2
def split(x, y, test_share, seed):
    """Return x_train, x_test, y_train, y_test, after shuffling the rows."""
    pass


# Q3
def scale(x_train, x_test):
    """Return both tables scaled with the mean and spread of the training rows."""
    pass


# Q4
def gini(y):
    """Return the Gini impurity of a list of 0 and 1."""
    pass


# Q5
def best_cut(x, y):
    """Return (cut, impurity) of the best question "is x at most cut?"."""
    pass


# Q6
def fit_line(x, y, rate=0.1, steps=2000):
    """Return (weight, bias) of the line with the lowest squared error, by gradient descent."""
    pass


# Q7
def auc(y, scores):
    """Return the chance that a random 1 has a higher score than a random 0."""
    pass


# Q8
def leak_suspects(table, target, limit=0.8):
    """Return the number columns that separate the target suspiciously well alone."""
    pass
