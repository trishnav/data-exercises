"""Watch a live model: has the world changed since it was trained? README.md has the details of each question."""
import numpy as np
import pandas as pd


# Q1
def monthly_share(rows, column, value):
    """Return a Series with, for each month, the percent of rows where column equals value."""
    month = rows["due_date"].str[:7]
    return ((rows[column] == value).groupby(month).mean() * 100).round(1)


# Q2
def psi(old, new):
    """Return the population stability index of two lists of shares."""
    old = np.maximum(np.asarray(old, dtype=float), 0.001)
    new = np.maximum(np.asarray(new, dtype=float), 0.001)
    return float(((new - old) * np.log(new / old)).sum())


# Q3
def psi_categories(old, new):
    """Return the PSI of two Series of categories."""
    names = sorted(set(old) | set(new))
    return psi([(old == name).mean() for name in names], [(new == name).mean() for name in names])


# Q4
def psi_numbers(old, new):
    """Return the PSI of two Series of numbers, cut into five groups at the quintiles of old."""
    old, new = old.dropna(), new.dropna()
    edges = np.unique(old.quantile([0.2, 0.4, 0.6, 0.8]))
    old_group, new_group = np.digitize(old, edges), np.digitize(new, edges)
    groups = range(len(edges) + 1)
    return psi([(old_group == g).mean() for g in groups], [(new_group == g).mean() for g in groups])


# Q5
def drift_report(old, new, columns):
    """Return a table with the PSI and a verdict for each column, the largest PSI first."""
    lines = []
    for column in columns:
        numbers = pd.api.types.is_numeric_dtype(old[column])
        value = psi_numbers(old[column], new[column]) if numbers else psi_categories(old[column], new[column])
        verdict = "stable" if value < 0.1 else "look closer" if value < 0.25 else "changed"
        lines.append({"column": column, "psi": round(value, 3), "verdict": verdict})
    return pd.DataFrame(lines).sort_values("psi", ascending=False, ignore_index=True)


# Q6
def with_final_labels(rows, today, wait_days=30):
    """Return the rows that were due at least wait_days before today."""
    due = pd.to_datetime(rows["due_date"])
    return rows[due <= pd.Timestamp(today) - pd.Timedelta(days=wait_days)]


# Q7
def expected_and_real(rows, group):
    """Return a table per group: rows, expected and real percent of bounces, and the gap."""
    table = rows.groupby(group).agg(rows=("bounced", "size"), expected=("chance", "mean"), real=("bounced", "mean"))
    table["gap"] = ((table["real"] - table["expected"]) * 100).round(1)
    table[["expected", "real"]] = (table[["expected", "real"]] * 100).round(1)
    return table[["rows", "expected", "real", "gap"]]


# Q8
def advice(report, table, max_gap, min_rows):
    """Return what the team should do next."""
    enough = table[table["rows"] >= min_rows]
    if (enough["gap"].abs() > max_gap).any():
        return "retrain"
    if (report["verdict"] == "changed").any():
        return "watch closely"
    return "keep going"
