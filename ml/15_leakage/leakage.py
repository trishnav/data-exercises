"""Find the leaks and remove them. Look at README.md for the details of each question."""
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.model_selection import GroupKFold, KFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

# Given: honest columns, and a function that builds the table with leaks. You don't need to change this part.
HONEST = ["emi_no", "past_bounces", "bounced_last", "bureau_score", "emi_to_income", "amount_due"]


def build_table(features, emis, loans):
    """Join the three tables of Luit Finance and add new columns, some of them leaks."""
    table = features.merge(emis[["emi_id", "paid_on", "amount_paid"]], on="emi_id")
    table = table.merge(loans[["loan_id", "customer_id", "disbursed_on", "outstanding"]], on="loan_id")
    due = pd.to_datetime(table["due_date"])
    table["days_late"] = (pd.to_datetime(table["paid_on"]) - due).dt.days
    table["loan_age_days"] = (due - pd.to_datetime(table["disbursed_on"])).dt.days
    table["loan_bounce_rate"] = table.groupby("loan_id")["bounced"].transform("mean")
    return table


def make_model():
    """Return an unfitted Pipeline for number columns."""
    return Pipeline([
        ("fill", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
        ("model", LogisticRegression()),
    ])


# Q1
def known_too_late():
    """Return a list with the new columns that you can't know before the due date."""
    pass


# Q2
def score_alone(table, column):
    """Return the average precision of one column alone, high to low or low to high, whichever is better."""
    pass


# Q3
def suspects(table, columns, limit):
    """Return the columns whose score alone is at least the limit, highest score first."""
    pass


# Q4
def shared_customers(train, valid):
    """Return the share of the rows in valid whose customer also appears in train."""
    pass


# Q5
def honest_bounce_rate(table):
    """Return the share of the earlier EMIs of the loan that bounced. The first EMI gets 0."""
    pass


# Q6
def fill_missing(train, valid, column):
    """Fill the gaps of both tables with the median of train. Return two new Series."""
    pass


# Q7
def mixed_and_grouped(table, columns):
    """Return the mean average precision with mixed folds and with customers kept together."""
    pass


# Q8
def before_and_after(table):
    """Score the model with every new column, and again without the leaks."""
    pass
