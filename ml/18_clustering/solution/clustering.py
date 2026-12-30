"""Find groups of customers. You write k-means by hand first, then use scikit-learn. See README.md."""
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler


# Q1
def distance(a, b):
    """Return the straight-line distance between two points."""
    return float(np.sqrt(((np.asarray(a) - np.asarray(b)) ** 2).sum()))


# Q2
def nearest(points, centres):
    """Return, for each point, the position of its nearest centre."""
    return [int(np.argmin([distance(point, centre) for centre in centres])) for point in points]


# Q3
def move_centres(points, labels, k):
    """Return the mean of the points of each group, as a NumPy array with one row per group."""
    points, labels = np.asarray(points), np.asarray(labels)
    return np.array([points[labels == group].mean(axis=0) for group in range(k)])


# Q4
def k_means(points, centres):
    """Repeat the two steps until no point changes its group. Return the labels and the centres."""
    labels = nearest(points, centres)
    while True:
        centres = move_centres(points, labels, len(centres))
        new_labels = nearest(points, centres)
        if new_labels == labels:
            return labels, centres
        labels = new_labels


# Q5
def customer_table(customers, loans, emis):
    """Return one row per customer with monthly_income, borrowed and late_share."""
    late = emis["paid_on"].isna() | (emis["paid_on"] > emis["due_date"])
    emis = emis.assign(late=late.astype(int)).merge(loans[["loan_id", "customer_id"]], on="loan_id")
    table = customers.set_index("customer_id")[["monthly_income"]].copy()
    table["borrowed"] = loans.groupby("customer_id")["principal"].sum()
    table["late_share"] = emis.groupby("customer_id")["late"].mean()
    return table.dropna()


# Q6
def find_groups(table, k):
    """Scale the table and return the k-means label of each row."""
    scaled = StandardScaler().fit_transform(table)
    return KMeans(n_clusters=k, n_init=10, random_state=0).fit_predict(scaled)


# Q7
def silhouettes(table, choices):
    """Return a dictionary: for each number of groups, the silhouette score."""
    scaled = StandardScaler().fit_transform(table)
    return {k: round(float(silhouette_score(scaled, find_groups(table, k))), 2) for k in choices}


# Q8
def describe_groups(table, labels):
    """Return one row per group: customers, share and the median of every column. The largest group comes first."""
    groups = table.groupby(np.asarray(labels))
    out = groups.median()
    out.insert(0, "customers", groups.size())
    out.insert(1, "share", (100 * out["customers"] / len(table)).round(1))
    return out.sort_values("customers", ascending=False)
