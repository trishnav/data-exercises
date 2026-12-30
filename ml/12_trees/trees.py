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
    pass


# Q2
def split_gini(values, y, cut):
    """Return the Gini of the two groups values <= cut and values > cut, weighted by their size."""
    pass


# Q3
def best_split(values, y):
    """Try every cut halfway between two neighbouring values. Return (cut, gini) of the best one."""
    pass


# Q4
def first_question(table, columns, target):
    """Return (column, cut) with the lowest Gini over all columns."""
    pass


# Q5
def follow_the_tree(past_bounces, bounced_last, bureau_score):
    """Return the chance that the printed tree in README.md gives."""
    pass


# Q6
def depth_scores(train, valid, depths):
    """Return one row per depth with the columns depth, train and valid (average precision, 3 decimals)."""
    pass


# Q7
def check_the_rule(emis):
    """Check the rule 'at least 3 past bounces and the last one bounced' on a table of EMIs."""
    pass
