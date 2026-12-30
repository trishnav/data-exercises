"""Did the reminder help? Look at README.md for the details of each question."""
import math

import pandas as pd
from scipy import stats


# Q1
def group_sizes(test):
    """Return a dictionary: group name -> number of accounts."""
    return test["group_name"].value_counts().to_dict()


# Q2
def product_mix(test):
    """Return a table: one row per product, one column per group, the percent of that group."""
    mix = pd.crosstab(test["product"], test["group_name"], normalize="columns")
    return (mix * 100).round(1)


# Q3
def on_time_rates(test):
    """Return a dictionary with the two rates and their difference."""
    rates = test.groupby("group_name")["paid_on_time"].mean() * 100
    return {
        "reminder": round(rates["reminder"], 1),
        "no_reminder": round(rates["no_reminder"], 1),
        "difference": round(rates["reminder"] - rates["no_reminder"], 1),
    }


# Q4
def difference_interval(new, old):
    """Return (low, high), the 95% interval for the rate of new minus the rate of old."""
    p_new, p_old = new.mean(), old.mean()
    error = math.sqrt(p_new * (1 - p_new) / len(new) + p_old * (1 - p_old) / len(old))
    gap = p_new - p_old
    return gap - 1.96 * error, gap + 1.96 * error


# Q5
def sample_size(p_old, p_new):
    """Return the number of accounts needed in EACH group."""
    spread = p_old * (1 - p_old) + p_new * (1 - p_new)
    return math.ceil(7.84 * spread / (p_new - p_old) ** 2)


# Q6
def peek(test, step):
    """Return the list of p-values you would see by checking after every `step` rows."""
    p_values = []
    for rows in range(step, len(test) + 1, step):
        so_far = test.head(rows)
        new = so_far[so_far["group_name"] == "reminder"]["paid_on_time"]
        old = so_far[so_far["group_name"] == "no_reminder"]["paid_on_time"]
        p_values.append(round(float(stats.ttest_ind(new, old, equal_var=False).pvalue), 3))
    return p_values


# Q7
def decide(low, high, smallest_worth_it):
    """Return "launch", "stop" or "not sure yet"."""
    if low >= smallest_worth_it:
        return "launch"
    if high < smallest_worth_it:
        return "stop"
    return "not sure yet"


# Q8
def decide_by_product(test, smallest_worth_it):
    """Return a dictionary: product -> decision, using only the rows of that product."""
    decisions = {}
    for product in sorted(test["product"].unique()):
        rows = test[test["product"] == product]
        new = rows[rows["group_name"] == "reminder"]["paid_on_time"]
        old = rows[rows["group_name"] == "no_reminder"]["paid_on_time"]
        low, high = difference_interval(new, old)
        decisions[product] = decide(low, high, smallest_worth_it)
    return decisions
