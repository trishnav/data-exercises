"""Check a model group by group. See README.md for the details of each question."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


# Q1
def age_groups(ages):
    """Return a list with "under 30", "30 to 44" or "45 and over" for each age."""
    return ["under 30" if age < 30 else "30 to 44" if age < 45 else "45 and over" for age in ages]


# Q2
def rates(actual, flagged):
    """Return a dictionary with stopped, good_stopped and bad_caught, in percent."""
    actual, flagged = np.asarray(actual), np.asarray(flagged)
    return {
        "stopped": round(float(100 * flagged.mean()), 1),
        "good_stopped": round(float(100 * flagged[actual == 0].mean()), 1),
        "bad_caught": round(float(100 * flagged[actual == 1].mean()), 1),
    }


# Q3
def rates_by_group(actual, flagged, group):
    """Return a table with one row per group: clients, stopped, good_stopped, bad_caught."""
    actual, flagged, group = np.asarray(actual), np.asarray(flagged), np.asarray(group)
    rows = {}
    for name in sorted(set(group)):
        here = group == name
        rows[name] = {"clients": int(here.sum()), **rates(actual[here], flagged[here])}
    return pd.DataFrame(rows).T


# Q4
def biggest_gap(table, column, minimum=100):
    """Return the highest minus the lowest rate in a column, using only groups with enough clients."""
    enough = table[table["clients"] >= minimum][column]
    return round(float(enough.max() - enough.min()), 1)


# Q5
def possible_proxies(clients, column, features, strongest=2):
    """Return the names of the features that move most closely with the column."""
    links = clients[features].corrwith(clients[column]).abs()
    return links.sort_values(ascending=False).index[:strongest].tolist()


# Q6
def gap_after_training(train, test, features, cutoff):
    """Train without looking at the groups, then return the gap between men and women in good_stopped."""
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    model.fit(train[features], train["defaulted"])
    flagged = model.predict_proba(test[features])[:, 1] >= cutoff
    return biggest_gap(rates_by_group(test["defaulted"], flagged, test["sex"]), "good_stopped")


# Q7
def cutoffs_for_same_catch(actual, risk, group, share):
    """For each group, return the highest cutoff that still catches at least this share of the bad cases."""
    actual, risk, group = np.asarray(actual), np.asarray(risk), np.asarray(group)
    cutoffs = {}
    for name in sorted(set(group)):
        bad = np.sort(risk[(group == name) & (actual == 1)])[::-1]
        needed = int(np.ceil(share * len(bad)))
        cutoffs[name] = float(bad[needed - 1])
    return cutoffs
