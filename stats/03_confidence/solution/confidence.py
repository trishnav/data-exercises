"""Look at README.md for the details of each question."""
import numpy as np
import pandas as pd


def standard_error(values):
    """Q1: Standard deviation divided by the square root of the count."""
    return values.std() / len(values) ** 0.5


def mean_interval(values):
    """Q2: The 95% interval for the mean: (low, high)."""
    margin = 1.96 * standard_error(values)
    return values.mean() - margin, values.mean() + margin


def share_interval(yes, total):
    """Q3: The 95% interval for a share: (low, high)."""
    share = yes / total
    margin = 1.96 * (share * (1 - share) / total) ** 0.5
    return share - margin, share + margin


def many_sample_means(values, size, times, seed):
    """Q4: Draw `times` samples of `size` values and return the mean of each, in a list."""
    rng = np.random.default_rng(seed)
    means = []
    for _ in range(times):
        sample = rng.choice(values, size)
        means.append(sample.mean())
    return means


def hit_rate(values, size, times, seed):
    """Q5: The share of samples whose 95% interval contains the true mean of `values`."""
    truth = values.mean()
    rng = np.random.default_rng(seed)
    hits = 0
    for _ in range(times):
        sample = pd.Series(rng.choice(values, size))
        low, high = mean_interval(sample)
        if low <= truth <= high:
            hits = hits + 1
    return hits / times


def approval_by_branch(applications):
    """Q6: Approval rate of each branch, with its 95% interval."""
    decided = applications[applications["status"].isin(["approved", "rejected"])]
    decided = decided.assign(approved=decided["status"] == "approved")
    table = decided.groupby("branch_id")["approved"].agg(["size", "sum"])
    low, high = share_interval(table["sum"], table["size"])
    return pd.DataFrame({
        "decided": table["size"],
        "percent": (table["sum"] / table["size"] * 100).round(1),
        "low": (low * 100).round(1),
        "high": (high * 100).round(1),
    })
