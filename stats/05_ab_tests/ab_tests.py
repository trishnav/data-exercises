"""Did the reminder help? Look at README.md for the details of each question."""
import math

import pandas as pd
from scipy import stats


# Q1
def group_sizes(test):
    """Return a dictionary: group name -> number of accounts."""
    pass


# Q2
def product_mix(test):
    """Return a table: one row per product, one column per group, the percent of that group."""
    pass


# Q3
def on_time_rates(test):
    """Return a dictionary with the two rates and their difference."""
    pass


# Q4
def difference_interval(new, old):
    """Return (low, high), the 95% interval for the rate of new minus the rate of old."""
    pass


# Q5
def sample_size(p_old, p_new):
    """Return the number of accounts needed in EACH group."""
    pass


# Q6
def peek(test, step):
    """Return the list of p-values you would see by checking after every `step` rows."""
    pass


# Q7
def decide(low, high, smallest_worth_it):
    """Return "launch", "stop" or "not sure yet"."""
    pass


# Q8
def decide_by_product(test, smallest_worth_it):
    """Return a dictionary: product -> decision, using only the rows of that product."""
    pass
