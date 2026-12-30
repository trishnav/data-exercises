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
    return np.array_split(np.arange(n), k)


# Q2
def cross_validate(model, X, y, k):
    """Return k accuracy scores. Each fold is the exam once, the other folds are for learning."""
    scores = []
    for exam in make_folds(len(X), k):
        learn = np.setdiff1d(np.arange(len(X)), exam)
        fresh = clone(model).fit(X[learn], y[learn])
        scores.append(float((fresh.predict(X[exam]) == y[exam]).mean()))
    return scores


# Q3
def month_folds(due_dates, k):
    """For each of the last k due dates, return (positions of earlier rows, positions of its rows)."""
    due_dates = np.asarray(due_dates)
    months = sorted(set(due_dates))
    return [(np.where(due_dates < month)[0], np.where(due_dates == month)[0]) for month in months[-k:]]


# Q4
def summary(scores):
    """Return (mean, standard deviation) of the scores, each rounded to 3 decimals."""
    return round(float(np.mean(scores)), 3), round(float(np.std(scores)), 3)


# Q5
def tune(train, grid, folds):
    """Try every combination in the grid for the boosting model and return the fitted search."""
    boosting = make_model(HistGradientBoostingClassifier(random_state=0))
    search = GridSearchCV(boosting, grid, cv=folds, scoring="average_precision")
    return search.fit(train[FEATURES], train["bounced"])


# Q6
def final_exam(emis, first_test_day, grid):
    """Choose between two models on the rows before the test period, then score the winner once."""
    before = emis[emis["due_date"] < first_test_day]
    test = emis[emis["due_date"] >= first_test_day]
    X, y = before[FEATURES], before["bounced"]
    folds = month_folds(before["due_date"], 5)

    search = tune(before, grid, folds)
    logistic = make_model().fit(X, y)
    logistic_score = cross_val_score(make_model(), X, y, cv=folds, scoring="average_precision").mean()

    if search.best_score_ > logistic_score:
        winner, model, cv_score = "boosting", search, search.best_score_
    else:
        winner, model, cv_score = "logistic", logistic, logistic_score
    chance = model.predict_proba(test[FEATURES])[:, 1]
    return {
        "winner": winner,
        "cv_score": round(float(cv_score), 2),
        "test_score": round(float(average_precision_score(test["bounced"], chance)), 2),
        "rule_score": round(float(average_precision_score(test["bounced"], test["past_bounces"])), 2),
    }
