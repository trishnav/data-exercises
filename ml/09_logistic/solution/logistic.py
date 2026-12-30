"""Which EMI will bounce? Look at README.md for the details of each question."""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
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
def sigmoid(z):
    """Turn any number, or an array of numbers, into a chance between 0 and 1."""
    return 1 / (1 + np.exp(-np.asarray(z)))


# Q2
def chance_of_bounce(values, weights, intercept):
    """Return the chance for one row: weighted sum plus intercept, through the sigmoid."""
    return sigmoid(np.dot(values, weights) + intercept)


# Q3
def split_by_date(emis):
    """Return (train, valid, test): before May 2026, May to July 2026, August 2026 and later."""
    train = emis[emis["due_date"] < "2026-05-01"]
    valid = emis[(emis["due_date"] >= "2026-05-01") & (emis["due_date"] < "2026-08-01")]
    test = emis[emis["due_date"] >= "2026-08-01"]
    return train, valid, test


# Q4
def log_loss(y, chance):
    """Return the mean of -log(the chance the model gave to what really happened)."""
    y, chance = np.asarray(y), np.asarray(chance)
    given_to_truth = np.where(y == 1, chance, 1 - chance)
    return -np.log(given_to_truth).mean()


# Q5
def times_the_odds(weight):
    """Return the number that the odds are multiplied by when the feature goes up by 1 step."""
    return round(float(np.exp(weight)), 2)


# Q6
def train_model(train):
    """Return make_model() fitted on FEATURES, with `bounced` as the target."""
    return make_model().fit(train[FEATURES], train["bounced"])


# Q7
def call_list(model, emis, n):
    """Return the n EMIs with the highest chance: columns emi_id and chance, highest first."""
    table = emis[["emi_id"]].copy()
    table["chance"] = model.predict_proba(emis[FEATURES])[:, 1]
    return table.sort_values("chance", ascending=False).head(n)
