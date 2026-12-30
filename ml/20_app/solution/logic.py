"""Everything the page needs, without any Streamlit. See README.md for the details of each question."""
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ["past_bounces", "bounced_last", "emi_to_income"]


def load_emis():
    """Find the data folder of this repository and read the EMIs. This one is done for you."""
    for folder in Path(__file__).resolve().parents:
        path = folder / "data" / "luit" / "emi_features.csv"
        if path.exists():
            return pd.read_csv(path)
    raise FileNotFoundError("data/luit/emi_features.csv is not in this repository")


def train_model(emis):
    """Return a fitted pipeline. This one is done for you."""
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    return model.fit(emis[FEATURES], emis["bounced"])


# Q1
def make_row(past_bounces, bounced_last, income, emi):
    """Turn what the user typed into a table with one row and the columns of FEATURES."""
    return pd.DataFrame([[past_bounces, int(bounced_last), emi / income]], columns=FEATURES)


# Q2
def find_problem(past_bounces, bounced_last, income, emi):
    """Return a sentence about the first thing that can't be right, or an empty string."""
    if income <= 0:
        return "The income must be more than 0."
    if emi <= 0:
        return "The EMI must be more than 0."
    if bounced_last and past_bounces == 0:
        return "The last payment bounced, so there is at least 1 past bounce."
    return ""


# Q3
def risk_percent(model, row):
    """Return the risk of a bounce in percent, as a whole number."""
    return round(float(model.predict_proba(row)[0, 1]) * 100)


# Q4
def advice(percent):
    """Return what the branch should do."""
    if percent >= 30:
        return "Call the customer before the due date"
    if percent >= 15:
        return "Send a reminder"
    return "Do nothing"
