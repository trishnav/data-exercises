"""Explain what a model does, first in general and then for one customer. See README.md for each question."""
import numpy as np
import pandas as pd
from sklearn.inspection import permutation_importance

FEATURES = ["past_bounces", "bounced_last", "bureau_score", "emi_to_income", "amount_due"]


# Q1
def coefficient_table(names, coefficients):
    """Return the coefficients as a Series, the strongest first."""
    return pd.Series(coefficients, index=names).sort_values(key=abs, ascending=False)


# Q2
def odds_multiplier(coefficient):
    """Return the number that the odds are multiplied by when the feature goes up by one step."""
    return round(float(np.exp(coefficient)), 2)


# Q3
def score_drop(model, X, y, column, score, rng):
    """Return how much the score falls when one column is shuffled."""
    before = score(y, model.predict_proba(X)[:, 1])
    shuffled = X.copy()
    shuffled[column] = rng.permutation(X[column].to_numpy())
    return before - score(y, model.predict_proba(shuffled)[:, 1])


# Q4
def importance_table(model, X, y, repeats=5, seed=0):
    """Return the mean drop in average precision for each column, the biggest first."""
    result = permutation_importance(model, X, y, scoring="average_precision", n_repeats=repeats, random_state=seed)
    return pd.Series(result.importances_mean, index=X.columns).sort_values(ascending=False)


# Q5
def average_risk(model, X, column, values):
    """For each value, give it to every row and return the list of mean risks."""
    risks = []
    for value in values:
        changed = X.copy()
        changed[column] = value
        risks.append(float(model.predict_proba(changed)[:, 1].mean()))
    return risks


# Q6
def effects(model, row, typical):
    """Return how much the risk of one customer falls when each value becomes the typical one."""
    risk = model.predict_proba(row)[0, 1]
    out = {}
    for column in row.columns:
        changed = row.copy()
        changed[column] = typical[column]
        out[column] = float(risk - model.predict_proba(changed)[0, 1])
    return pd.Series(out).sort_values(ascending=False)


# Q7
def customer_message(customer_effects, wording, top=2, smallest=0.01):
    """Return one plain sentence with the main reasons."""
    reasons = [wording[name] for name, effect in customer_effects.items() if effect >= smallest][:top]
    if not reasons:
        return "Nothing in your record stands out."
    return "The main reasons: " + " and ".join(reasons) + "."
