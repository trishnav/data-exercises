"""How good is a yes-or-no model? Look at README.md for the details of each question."""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# Given: the columns and the preparation from the lesson. You don't need to change this part.
NUMBERS = ["emi_no", "past_bounces", "bounced_last", "bureau_score", "emi_to_income", "amount_due"]
FEATURES = NUMBERS + ["product"]


def make_model(last_step=None):
    """Return an unfitted Pipeline: fill and scale the numbers, one-hot the product, then the model."""
    if last_step is None:
        last_step = LogisticRegression()
    prepare = ColumnTransformer([
        ("numbers", Pipeline([("fill", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), NUMBERS),
        ("product", OneHotEncoder(handle_unknown="ignore"), ["product"]),
    ])
    return Pipeline([("prepare", prepare), ("model", last_step)])


# Q1
def confusion(y, flagged):
    """Return a dictionary with the four counts tp, fp, fn and tn."""
    pass


# Q2
def accuracy(y, flagged):
    """Return the share of rows where the model was right."""
    pass


# Q3
def precision_and_recall(y, flagged):
    """Return (precision, recall). A division by zero counts as 0."""
    pass


# Q4
def precision_at(y, chance, n):
    """Return the share of real bounces among the n rows with the highest chance."""
    pass


# Q5
def curve(y, chance):
    """Walk down the sorted list and return a DataFrame with precision and recall after each row."""
    pass


# Q6
def average_precision(y, chance):
    """Return the mean of the precision at each row that really bounced."""
    pass


# Q7
def compare(train, valid):
    """Return the average precision of chance, of the simple rule and of the model, rounded to 2 decimals."""
    pass
