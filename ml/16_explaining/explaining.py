"""Explain what a model does, first in general and then for one customer. See README.md for each question."""
import numpy as np
import pandas as pd
from sklearn.inspection import permutation_importance

FEATURES = ["past_bounces", "bounced_last", "bureau_score", "emi_to_income", "amount_due"]


# Q1
def coefficient_table(names, coefficients):
    """Return the coefficients as a Series, the strongest first."""
    pass


# Q2
def odds_multiplier(coefficient):
    """Return the number that the odds are multiplied by when the feature goes up by one step."""
    pass


# Q3
def score_drop(model, X, y, column, score, rng):
    """Return how much the score falls when one column is shuffled."""
    pass


# Q4
def importance_table(model, X, y, repeats=5, seed=0):
    """Return the mean drop in average precision for each column, the biggest first."""
    pass


# Q5
def average_risk(model, X, column, values):
    """For each value, give it to every row and return the list of mean risks."""
    pass


# Q6
def effects(model, row, typical):
    """Return how much the risk of one customer falls when each value becomes the typical one."""
    pass


# Q7
def customer_message(customer_effects, wording, top=2, smallest=0.01):
    """Return one plain sentence with the main reasons."""
    pass
