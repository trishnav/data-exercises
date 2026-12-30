"""Check a model group by group. See README.md for the details of each question."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


# Q1
def age_groups(ages):
    """Return a list with "under 30", "30 to 44" or "45 and over" for each age."""
    pass


# Q2
def rates(actual, flagged):
    """Return a dictionary with stopped, good_stopped and bad_caught, in percent."""
    pass


# Q3
def rates_by_group(actual, flagged, group):
    """Return a table with one row per group: clients, stopped, good_stopped, bad_caught."""
    pass


# Q4
def biggest_gap(table, column, minimum=100):
    """Return the highest minus the lowest rate in a column, using only groups with enough clients."""
    pass


# Q5
def possible_proxies(clients, column, features, strongest=2):
    """Return the names of the features that move most closely with the column."""
    pass


# Q6
def gap_after_training(train, test, features, cutoff):
    """Train without looking at the groups, then return the gap between men and women in good_stopped."""
    pass


# Q7
def cutoffs_for_same_catch(actual, risk, group, share):
    """For each group, return the highest cutoff that still catches at least this share of the bad cases."""
    pass
