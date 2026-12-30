"""Do two columns move together, and why? Look at README.md for the details of each question."""
import matplotlib.pyplot as plt
import pandas as pd


# Q1
def pearson(df, x, y):
    """Return the Pearson correlation of columns x and y, rounded to 2 decimals."""
    return round(df[x].corr(df[y]), 2)


# Q2
def spearman(df, x, y):
    """Return the Spearman correlation of columns x and y, rounded to 2 decimals."""
    return round(df[x].corr(df[y], method="spearman"), 2)


# Q3
def scatter(df, x, y):
    """Draw a scatter chart of y against x and return the axes."""
    fig, ax = plt.subplots()
    ax.scatter(df[x], df[y], alpha=0.3)
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    ax.set_title(f"{y} against {x}")
    return ax


# Q4
def pearson_without_top(df, x, y, rows):
    """Return the Pearson correlation after leaving out the rows with the largest y."""
    kept = df.sort_values(y).head(len(df) - rows)
    return pearson(kept, x, y)


# Q5
def add_late_share(loans, emis):
    """Return the loans that have at least one EMI, with a new column late_share."""
    late = emis["paid_on"].isna() | (emis["paid_on"] > emis["due_date"])
    shares = emis.assign(late_share=late.astype(int)).groupby("loan_id")["late_share"].mean().reset_index()
    return loans.merge(shares, on="loan_id")


# Q6
def pearson_by_group(df, x, y, group):
    """Return a dictionary: each value of group -> the Pearson correlation inside it."""
    return {name: pearson(rows, x, y) for name, rows in df.groupby(group)}


# Q7
def small_and_large(df):
    """Return a dictionary: product -> (late percent of small loans, late percent of large loans)."""
    result = {}
    for product, rows in df.groupby("product"):
        middle = rows["principal"].median()
        small = rows[rows["principal"] <= middle]["late_share"].mean() * 100
        large = rows[rows["principal"] > middle]["late_share"].mean() * 100
        result[product] = (round(small, 1), round(large, 1))
    return result
