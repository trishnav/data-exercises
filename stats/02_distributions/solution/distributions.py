"""Look at README.md for the details of each question."""
import numpy as np
import pandas as pd


def share_below(values, limit):
    """Q1: The share of values that are lower than `limit`, between 0 and 1."""
    return (values < limit).mean()


def count_in_bins(values, edges):
    """Q2: How many values fall in each bin? Return a list."""
    counts, _ = np.histogram(values, bins=edges)
    return counts.tolist()


def share_within(values, steps):
    """Q3: The share of values at most `steps` standard deviations from the mean."""
    distance = (values - values.mean()).abs()
    return (distance <= steps * values.std()).mean()


def z_scores(values):
    """Q4: How many standard deviations is each value above (+) or below (-) the mean?"""
    return (values - values.mean()) / values.std()


def fences(values):
    """Q5: Return the lower and the upper fence of the 1.5 x IQR rule."""
    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    reach = 1.5 * (q3 - q1)
    return q1 - reach, q3 + reach


def outliers(df, column):
    """Q6: The rows of `df` whose value in `column` lies outside the fences."""
    low, high = fences(df[column])
    outside = (df[column] < low) | (df[column] > high)
    return df[outside]


def tail(values):
    """Q7: Return "right", "left" or "even", from the mean and the median."""
    gap = (values.mean() - values.median()) / values.std()
    if gap > 0.1:
        return "right"
    if gap < -0.1:
        return "left"
    return "even"


def lateness_bands(days):
    """Q8: The percent of late EMIs in each band: 1-7, 8-30 and over 30 days."""
    late = days[days > 0]
    return {
        "1-7": round((late <= 7).mean() * 100, 1),
        "8-30": round(((late >= 8) & (late <= 30)).mean() * 100, 1),
        "over 30": round((late > 30).mean() * 100, 1),
    }
