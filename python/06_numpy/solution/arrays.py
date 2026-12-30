import numpy as np


def make_array(amounts):
    """Q1: Turn a list of numbers into a NumPy array."""
    return np.array(amounts)


def add_charge(amounts, percent):
    """Q2: Add a charge of `percent` to every amount. Round to 2 decimals."""
    return np.round(amounts * (1 + percent / 100), 2)


def count_above(amounts, limit):
    """Q3: Count the amounts that are greater than `limit`. Return an int."""
    return int(np.sum(amounts > limit))


def average_above(amounts, limit):
    """Q4: Average of the amounts greater than `limit`, 2 decimals. 0.0 if there are none."""
    big = amounts[amounts > limit]
    if len(big) == 0:
        return 0.0
    return round(float(big.mean()), 2)


def label_sizes(amounts):
    """Q5: An array with "big" for 50000 or more and "small" for the rest."""
    return np.where(amounts >= 50000, "big", "small")


def average_score(scores):
    """Q6: Average score, skipping missing ones (np.nan), 1 decimal."""
    return round(float(np.nanmean(scores)), 1)


def branch_totals(table):
    """Q7: `table` has one row per branch and one column per month. Total per branch."""
    return table.sum(axis=1)


def collection_rate(due, paid):
    """Q8: Out of all the money due, the percent that was paid, 1 decimal. 0.0 if nothing was due."""
    if due.sum() == 0:
        return 0.0
    return round(float(paid.sum() / due.sum() * 100), 1)
