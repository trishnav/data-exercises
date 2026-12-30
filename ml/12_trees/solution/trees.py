"""Build and read decision trees. Look at README.md for the details of each question."""
import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score
from sklearn.tree import DecisionTreeClassifier

# Given: the number columns of data/luit/emi_features.csv.
NUMBERS = ["emi_no", "past_bounces", "bounced_last", "bureau_score", "emi_to_income", "amount_due"]


# Q1
def gini(y):
    """Return the Gini impurity of a group of 0s and 1s. An empty group has 0."""
    if len(y) == 0:
        return 0
    p = np.mean(y)
    return 2 * p * (1 - p)


# Q2
def split_gini(values, y, cut):
    """Return the Gini of the two groups values <= cut and values > cut, weighted by their size."""
    values, y = np.asarray(values), np.asarray(y)
    left, right = y[values <= cut], y[values > cut]
    return (len(left) * gini(left) + len(right) * gini(right)) / len(y)


# Q3
def best_split(values, y):
    """Try every cut halfway between two neighbouring values. Return (cut, gini) of the best one."""
    different = np.unique(values)
    best = None
    for low, high in zip(different[:-1], different[1:]):
        cut = (low + high) / 2
        score = split_gini(values, y, cut)
        if best is None or score < best[1]:
            best = (cut, score)
    return best


# Q4
def first_question(table, columns, target):
    """Return (column, cut) with the lowest Gini over all columns."""
    best = None
    for column in columns:
        cut, score = best_split(table[column], table[target])
        if best is None or score < best[2]:
            best = (column, cut, score)
    return best[0], best[1]


# Q5
def follow_the_tree(past_bounces, bounced_last, bureau_score):
    """Return the chance that the printed tree in README.md gives."""
    if past_bounces <= 2.5:
        if bounced_last <= 0.5:
            return 0.10
        return 0.20
    if bureau_score <= 650:
        return 0.60
    return 0.35


# Q6
def depth_scores(train, valid, depths):
    """Return one row per depth with the columns depth, train and valid (average precision, 3 decimals)."""
    rows = []
    for depth in depths:
        tree = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(train[NUMBERS], train["bounced"])
        row = {"depth": depth}
        for name, part in [("train", train), ("valid", valid)]:
            chance = tree.predict_proba(part[NUMBERS])[:, 1]
            row[name] = round(float(average_precision_score(part["bounced"], chance)), 3)
        rows.append(row)
    return pd.DataFrame(rows)


# Q7
def check_the_rule(emis):
    """Check the rule 'at least 3 past bounces and the last one bounced' on a table of EMIs."""
    risky = emis[(emis["past_bounces"] >= 3) & (emis["bounced_last"] == 1)]
    return {
        "calls": len(risky),
        "precision": round(float(risky["bounced"].mean()), 2),
        "recall": round(float(risky["bounced"].sum() / emis["bounced"].sum()), 2),
    }
