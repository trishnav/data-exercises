"""Score and tune a model without touching the test set. Look at README.md for the details of each question."""
import numpy as np
from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.model_selection import GridSearchCV, cross_val_score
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
def make_folds(n, k):
    """Cut the positions 0 to n - 1 into k folds of nearly the same size, in order."""
    pass


# Q2
def cross_validate(model, X, y, k):
    """Return k accuracy scores. Each fold is the exam once, the other folds are for learning."""
    pass


# Q3
def month_folds(due_dates, k):
    """For each of the last k due dates, return (positions of earlier rows, positions of its rows)."""
    pass


# Q4
def summary(scores):
    """Return (mean, standard deviation) of the scores, each rounded to 3 decimals."""
    pass


# Q5
def tune(train, grid, folds):
    """Try every combination in the grid for the boosting model and return the fitted search."""
    pass


# Q6
def final_exam(emis, first_test_day, grid):
    """Choose between two models on the rows before the test period, then score the winner once."""
    pass
