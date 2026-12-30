"""Many trees together. Look at README.md for the details of each question."""
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.metrics import average_precision_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor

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
def average_vote(chances):
    """Each inner list holds one tree's chances. Return the mean chance for each row."""
    pass


# Q2
def bootstrap(n, rng):
    """Return n row positions, drawn from 0 to n - 1 with repeats."""
    pass


# Q3
def left_out_share(n, rng):
    """Return the share of the n rows that one bootstrap sample never draws."""
    pass


# Q4
def grow_forest(X, y, trees, seed=0):
    """Return a list of fitted trees, each on its own bootstrap sample."""
    pass


# Q5
def forest_chance(forest, X):
    """Return the mean chance of a 1 over all trees."""
    pass


# Q6
def boost(X, y, rounds, learning_rate):
    """Boost small trees on the errors that are left. Return the predictions for X."""
    pass


# Q7
def compare_models(train, valid):
    """Return the average precision on valid of four models, rounded to 2 decimals."""
    pass
