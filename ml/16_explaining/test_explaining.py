import pytest
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import average_precision_score
from sklearn.pipeline import make_pipeline

from helpers import DATA, load

ex = load(__file__, "explaining")
FEATURES = ["past_bounces", "bounced_last", "bureau_score", "emi_to_income", "amount_due"]


class Rule:
    """A pretend model: the risk is 0.1, plus 0.3 per bounce, plus a tenth of `share`. It ignores `noise`."""

    def predict_proba(self, X):
        risk = 0.1 + 0.3 * X["bounces"].to_numpy() + 0.1 * X["share"].to_numpy()
        return np.column_stack([1 - risk, risk])


def small():
    X = pd.DataFrame({"bounces": [0, 0, 1, 1, 2, 2], "share": [0.0, 1.0, 0.0, 1.0, 0.0, 1.0], "noise": [5, 3, 8, 1, 9, 2]})
    return X, pd.Series([0, 0, 0, 1, 1, 1])


def luit():
    emis = pd.read_csv(DATA / "luit" / "emi_features.csv")
    old, new = emis[emis["due_date"] < "2026-07-01"], emis[emis["due_date"] >= "2026-07-01"]
    model = make_pipeline(SimpleImputer(strategy="median"),
                          RandomForestClassifier(n_estimators=60, min_samples_leaf=30, random_state=0))
    return model.fit(old[FEATURES], old["bounced"]), old, new


def test_q1_coefficient_table():
    got = ex.coefficient_table(["score", "bounces", "amount"], [-0.4, 0.9, 0.1])
    assert got is not None, "coefficient_table() returned nothing. Replace `pass` with your code and return the answer."
    assert list(got.index) == ["bounces", "score", "amount"], "Sort by size and ignore the sign: -0.4 is stronger than 0.1."
    assert list(got) == [0.9, -0.4, 0.1], "Keep the sign in the table."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_odds_multiplier():
    assert ex.odds_multiplier(0) == 1, "A coefficient of 0 changes nothing."
    assert ex.odds_multiplier(0.5) == 1.65
    assert ex.odds_multiplier(-0.5) == 0.61, "A negative coefficient makes the odds smaller."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_score_drop():
    X, y = small()
    before = X.copy()
    rng = np.random.default_rng(0)
    drops = [ex.score_drop(Rule(), X, y, "bounces", average_precision_score, rng) for _ in range(30)]
    assert None not in drops, "score_drop() returned nothing."
    assert np.mean(drops) > 0.1, "Shuffling a column that the model needs should lower the score. Return before minus after."
    assert abs(ex.score_drop(Rule(), X, y, "noise", average_precision_score, rng)) < 1e-9, "The model ignores `noise`."
    assert X.equals(before), "Shuffle a copy, not the table you were given."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_importance_table():
    model, _, new = luit()
    got = ex.importance_table(model, new[FEATURES], new["bounced"])
    assert got is not None, "importance_table() returned nothing."
    assert sorted(got.index) == sorted(FEATURES)
    assert got.is_monotonic_decreasing, "Put the biggest drop first."
    assert got.index[0] == "past_bounces" and 0.05 < got.iloc[0] < 0.5


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_average_risk():
    X, _ = small()
    got = ex.average_risk(Rule(), X, "bounces", [0, 1, 2])
    assert got is not None, "average_risk() returned nothing."
    assert np.allclose(got, [0.15, 0.45, 0.75]), "Give the value to every row, then take the mean of all the risks."
    assert X["bounces"].tolist() == [0, 0, 1, 1, 2, 2], "Change a copy, not the table you were given."
    model, _, new = luit()
    none, three = ex.average_risk(model, new[FEATURES], "past_bounces", [0, 3])
    assert none < three


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_effects():
    row = pd.DataFrame({"bounces": [2], "share": [0.0], "noise": [9]})
    got = ex.effects(Rule(), row, {"bounces": 0, "share": 0.5, "noise": 4})
    assert got is not None, "effects() returned nothing."
    assert list(got.index) == ["bounces", "noise", "share"], "Put the value that raises the risk most first."
    assert np.allclose(got.to_numpy(), [0.6, 0.0, -0.05]), "Change one value at a time, starting from the real row."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_customer_message():
    wording = {"bounces": "2 of your earlier payments bounced", "share": "the EMI is 40% of your income",
               "amount": "the EMI is large", "score": "your credit score is low"}
    got = ex.customer_message(pd.Series({"bounces": 0.3, "share": 0.1, "amount": 0.02, "score": -0.1}), wording)
    assert got == "The main reasons: 2 of your earlier payments bounced and the EMI is 40% of your income."
    one = ex.customer_message(pd.Series({"bounces": 0.3, "share": 0.001}), wording)
    assert one == "The main reasons: 2 of your earlier payments bounced.", "Leave out effects smaller than 0.01."
    assert ex.customer_message(pd.Series({"share": 0.004, "score": -0.2}), wording) == "Nothing in your record stands out."
