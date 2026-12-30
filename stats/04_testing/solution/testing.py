"""Is the difference real, or could it be luck? Look at README.md for the details of each question."""
import numpy as np
import pandas as pd
from scipy import stats


# Q1
def difference(a, b):
    """Return the mean of a minus the mean of b."""
    return np.mean(a) - np.mean(b)


# Q2
def shuffled_difference(a, b, rng):
    """Mix both groups, deal them out again, and return the new difference in means."""
    mixed = rng.permutation(np.concatenate([a, b]))
    return difference(mixed[:len(a)], mixed[len(a):])


# Q3
def p_value_by_shuffling(a, b, shuffles=2000, seed=1):
    """Return the p-value of the difference between a and b, found with a shuffle test."""
    rng = np.random.default_rng(seed)
    real = abs(difference(a, b))
    as_big = 0
    for _ in range(shuffles):
        if abs(shuffled_difference(a, b, rng)) >= real:
            as_big += 1
    return (as_big + 1) / (shuffles + 1)


# Q4
def p_value_by_t_test(a, b):
    """Return the p-value from SciPy's t-test, without assuming equal spread."""
    return stats.ttest_ind(a, b, equal_var=False).pvalue


# Q5
def first_emi_late(emis, loans, product):
    """Return a Series with 1 for each loan of this product whose first EMI was late, else 0."""
    first = emis[emis["emi_no"] == 1].merge(loans, on="loan_id")
    first = first[first["product"] == product]
    late = first["paid_on"].isna() | (first["paid_on"] > first["due_date"])
    return late.astype(int)


# Q6
def compare_products(emis, loans, first, second):
    """Return a dictionary that compares the late share of two products."""
    a = first_emi_late(emis, loans, first)
    b = first_emi_late(emis, loans, second)
    return {
        "first": round(a.mean() * 100, 1),
        "second": round(b.mean() * 100, 1),
        "difference": round(difference(a, b) * 100, 1),
        "p_value": round(p_value_by_t_test(a, b), 3),
    }


# Q7
def verdict(difference, p_value, smallest_that_matters):
    """Return the sentence that fits the result."""
    if p_value >= 0.05:
        return "not enough evidence"
    if abs(difference) < smallest_that_matters:
        return "real but too small to matter"
    return "real and big enough to matter"


# Q8
def age_verdict(calls, smallest_that_matters):
    """Compare the ages of people who said yes and no, and return (difference, verdict)."""
    yes = calls[calls["y"] == "yes"]["age"]
    no = calls[calls["y"] == "no"]["age"]
    gap = difference(yes, no)
    return round(gap, 1), verdict(gap, p_value_by_t_test(yes, no), smallest_that_matters)
