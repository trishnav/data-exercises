"""Save a model, load it again and use it safely. See README.md for the details of each question."""
import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ["past_bounces", "bounced_last", "bureau_score", "emi_to_income"]
LIMITS = {"past_bounces": (0, 60), "bounced_last": (0, 1), "bureau_score": (300, 900), "emi_to_income": (0, 2)}


# Q1
def train_model(emis):
    """Return one fitted pipeline: fill gaps with the median, scale, logistic regression."""
    pass


# Q2
def save_pack(model, path):
    """Save a dictionary with the model, its features and the scikit-learn version."""
    pass


# Q3
def same_predictions(model, path, rows):
    """Load the pack and return True if its model predicts the same as the one in memory."""
    pass


# Q4
def version_warning(pack):
    """Return a warning sentence if the model was saved with another version, else an empty string."""
    pass


# Q5
def find_problems(values):
    """Return a list of sentences, one for each value that is missing or out of range."""
    pass


# Q6
def predict_risk(pack, values):
    """Check the values, then return the risk as a number from 0 to 1. Raise ValueError for bad values."""
    pass
