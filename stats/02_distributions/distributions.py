"""Look at README.md for the details of each question."""
import numpy as np
import pandas as pd


def share_below(values, limit):
    """Q1: The share of values that are lower than `limit`, between 0 and 1."""
    pass


def count_in_bins(values, edges):
    """Q2: How many values fall in each bin? Return a list."""
    pass


def share_within(values, steps):
    """Q3: The share of values at most `steps` standard deviations from the mean."""
    pass


def z_scores(values):
    """Q4: How many standard deviations is each value above (+) or below (-) the mean?"""
    pass


def fences(values):
    """Q5: Return the lower and the upper fence of the 1.5 x IQR rule."""
    pass


def outliers(df, column):
    """Q6: The rows of `df` whose value in `column` lies outside the fences."""
    pass


def tail(values):
    """Q7: Return "right", "left" or "even", from the mean and the median."""
    pass


def lateness_bands(days):
    """Q8: The percent of late EMIs in each band: 1-7, 8-30 and over 30 days."""
    pass
