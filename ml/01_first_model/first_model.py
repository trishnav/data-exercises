"""Your first model: from the size of a loan to its EMI. Look at README.md for the details."""
import pandas as pd
from sklearn.linear_model import LinearRegression


# Q1
def pick_features(table):
    """Return the feature `principal` as a table with one column."""
    pass


# Q2
def pick_label(table):
    """Return the label `amount_due` as one column."""
    pass


# Q3
def train(table):
    """Return a LinearRegression model that has learned from the table."""
    pass


# Q4
def predict_emi(model, principal):
    """Return the predicted EMI for one loan, as a whole number."""
    pass


# Q5
def predict_many(model, principals):
    """Return a list with the predicted EMI for each loan, as whole numbers."""
    pass


# Q6
def bike_loans(loans, emis):
    """Return principal and amount_due for the bike loans that run for 18 months."""
    pass


# Q7
def biggest_loan(model, budget):
    """Return the biggest loan, in whole thousands up to 150000, whose predicted EMI fits the budget."""
    pass
