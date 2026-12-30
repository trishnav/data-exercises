"""How wrong is the model, and where? Look at README.md for the details."""
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error


# Q1
def mae(actual, predicted):
    """Return the mean absolute error."""
    return np.abs(actual - predicted).mean()


# Q2
def rmse(actual, predicted):
    """Return the root mean squared error."""
    return np.sqrt(((actual - predicted) ** 2).mean())


# Q3
def r_squared(actual, predicted):
    """Return R squared, without scikit-learn."""
    model = ((actual - predicted) ** 2).sum()
    mean_line = ((actual - actual.mean()) ** 2).sum()
    return 1 - model / mean_line


# Q4
def lean(actual, predicted):
    """Say if the model guesses too high or too low on average."""
    average = (predicted - actual).mean()
    if average > 0:
        return "too high"
    if average < 0:
        return "too low"
    return "balanced"


# Q5
def share_within(actual, predicted, percent):
    """Return the percent of rows whose error is at most `percent` percent of the real value."""
    close = np.abs(actual - predicted) <= actual * percent / 100
    return round(float(close.mean() * 100), 1)


# Q6
def scorecard(actual, predicted):
    """Return the three scores from scikit-learn in a dictionary."""
    return {
        "mae": round(float(mean_absolute_error(actual, predicted)), 1),
        "rmse": round(float(root_mean_squared_error(actual, predicted)), 1),
        "r2": round(float(r2_score(actual, predicted)), 3),
    }


# Q7
def errors_by_group(groups, actual, predicted):
    """Return a table with the number of rows and the mae of each group, the worst group first."""
    table = pd.DataFrame({"group": groups, "error": np.abs(actual - predicted)})
    out = table.groupby("group")["error"].agg(["size", "mean"]).reset_index()
    out.columns = ["group", "rows", "mae"]
    return out.sort_values("mae", ascending=False).reset_index(drop=True)


# Q8
def worst_group(groups, actual, predicted, smallest=100):
    """Return the name of the group with the largest mae, among groups with enough rows."""
    table = errors_by_group(groups, actual, predicted)
    return table[table["rows"] >= smallest]["group"].iloc[0]
