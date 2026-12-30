"""Is the difference real, or could it be luck? Look at README.md for the details of each question."""
import numpy as np
import pandas as pd
from scipy import stats


# Q1
def difference(a, b):
    """Return the mean of a minus the mean of b."""
    pass


# Q2
def shuffled_difference(a, b, rng):
    """Mix both groups, deal them out again, and return the new difference in means."""
    pass


# Q3
def p_value_by_shuffling(a, b, shuffles=2000, seed=1):
    """Return the p-value of the difference between a and b, found with a shuffle test."""
    pass


# Q4
def p_value_by_t_test(a, b):
    """Return the p-value from SciPy's t-test, without assuming equal spread."""
    pass


# Q5
def first_emi_late(emis, loans, product):
    """Return a Series with 1 for each loan of this product whose first EMI was late, else 0."""
    pass


# Q6
def compare_products(emis, loans, first, second):
    """Return a dictionary that compares the late share of two products."""
    pass


# Q7
def verdict(difference, p_value, smallest_that_matters):
    """Return the sentence that fits the result."""
    pass


# Q8
def age_verdict(calls, smallest_that_matters):
    """Compare the ages of people who said yes and no, and return (difference, verdict)."""
    pass
