"""Find groups of customers. You write k-means by hand first, then use scikit-learn. See README.md."""
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler


# Q1
def distance(a, b):
    """Return the straight-line distance between two points."""
    pass


# Q2
def nearest(points, centres):
    """Return, for each point, the position of its nearest centre."""
    pass


# Q3
def move_centres(points, labels, k):
    """Return the mean of the points of each group, as a NumPy array with one row per group."""
    pass


# Q4
def k_means(points, centres):
    """Repeat the two steps until no point changes its group. Return the labels and the centres."""
    pass


# Q5
def customer_table(customers, loans, emis):
    """Return one row per customer with monthly_income, borrowed and late_share."""
    pass


# Q6
def find_groups(table, k):
    """Scale the table and return the k-means label of each row."""
    pass


# Q7
def silhouettes(table, choices):
    """Return a dictionary: for each number of groups, the silhouette score."""
    pass


# Q8
def describe_groups(table, labels):
    """Return one row per group: customers, share and the median of every column. The largest group comes first."""
    pass
