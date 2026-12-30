"""Do two columns move together, and why? Look at README.md for the details of each question."""
import matplotlib.pyplot as plt
import pandas as pd


# Q1
def pearson(df, x, y):
    """Return the Pearson correlation of columns x and y, rounded to 2 decimals."""
    pass


# Q2
def spearman(df, x, y):
    """Return the Spearman correlation of columns x and y, rounded to 2 decimals."""
    pass


# Q3
def scatter(df, x, y):
    """Draw a scatter chart of y against x and return the axes."""
    pass


# Q4
def pearson_without_top(df, x, y, rows):
    """Return the Pearson correlation after leaving out the rows with the largest y."""
    pass


# Q5
def add_late_share(loans, emis):
    """Return the loans that have at least one EMI, with a new column late_share."""
    pass


# Q6
def pearson_by_group(df, x, y, group):
    """Return a dictionary: each value of group -> the Pearson correlation inside it."""
    pass


# Q7
def small_and_large(df):
    """Return a dictionary: product -> (late percent of small loans, late percent of large loans)."""
    pass
