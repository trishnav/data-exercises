"""Look at README.md for the details of each question."""
import pandas as pd


def shape_of(df):
    """Q1: Return (rows, columns) of the table."""
    return df.shape


def missing_percent(df):
    """Q2: Percent of missing values in each column that has any, highest first."""
    percent = (df.isna().mean() * 100).round(1)
    percent = percent[df.isna().any()]
    return percent.sort_values(ascending=False)


def count_repeats(df, ignore):
    """Q3: How many rows repeat an earlier row, when the columns in `ignore` are left out?"""
    return int(df.drop(columns=ignore).duplicated().sum())


def number_column(df, column):
    """Q4: A dictionary with min, median, max and missing for one column of numbers."""
    values = df[column]
    return {
        "min": values.min(),
        "median": values.median(),
        "max": values.max(),
        "missing": int(values.isna().sum()),
    }


def text_column(df, column):
    """Q5: A table with the count and the percent of each value, missing values included."""
    counts = df[column].value_counts(dropna=False)
    percent = (counts / len(df) * 100).round(1)
    return pd.DataFrame({"count": counts, "percent": percent})


def rate_by_group(df, group, flag, smallest):
    """Q6: Rows and percent of True in `flag` for each group with at least `smallest` rows."""
    table = df.groupby(group)[flag].agg(["size", "mean"])
    table = table[table["size"] >= smallest]
    result = pd.DataFrame({"rows": table["size"], "percent": (table["mean"] * 100).round(1)})
    return result.sort_values("percent", ascending=False)
