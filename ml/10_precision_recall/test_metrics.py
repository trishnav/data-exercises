import pytest
import numpy as np
import pandas as pd
from helpers import DATA, load
from sklearn.metrics import average_precision_score

ex = load(__file__, "metrics")

Y = [1, 1, 1, 0, 0, 0, 0, 0]
FLAGGED = [1, 1, 0, 1, 0, 0, 0, 0]


def test_q1_confusion():
    got = ex.confusion(Y, FLAGGED)
    assert got is not None, "confusion() returned nothing. Replace `pass` with your code and return the answer."
    assert got == {"tp": 2, "fp": 1, "fn": 1, "tn": 4}
    assert ex.confusion([1, 1], [0, 0]) == {"tp": 0, "fp": 0, "fn": 2, "tn": 0}


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_accuracy():
    got = ex.accuracy(Y, FLAGGED)
    assert got is not None, "accuracy() returned nothing."
    assert got == 0.75
    assert ex.accuracy([0] * 7 + [1], [0] * 8) == 0.875, "Saying no to everyone is right for 7 of 8 rows."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_precision_and_recall():
    got = ex.precision_and_recall([1, 1, 1, 1, 0, 0], [1, 0, 0, 0, 1, 0])
    assert got is not None, "precision_and_recall() returned nothing."
    assert tuple(got) == (0.5, 0.25), "Precision: right calls out of all calls. Recall: found bounces out of all bounces."
    assert tuple(ex.precision_and_recall([1, 0], [0, 0])) == (0, 0), "With nobody flagged, return 0 for both."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_precision_at():
    got = ex.precision_at([0, 1, 0, 1], [0.2, 0.9, 0.7, 0.4], 2)
    assert got is not None, "precision_at() returned nothing."
    assert got == 0.5, "The two highest chances are 0.9 and 0.7. One of them bounced."
    assert ex.precision_at([0, 1, 0, 1], [0.2, 0.9, 0.7, 0.4], 1) == 1


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_curve():
    got = ex.curve([0, 1, 0, 1], [0.2, 0.9, 0.7, 0.4])
    assert got is not None, "curve() returned nothing."
    assert list(got.columns) == ["precision", "recall"]
    assert np.allclose(got["precision"], [1, 1 / 2, 2 / 3, 2 / 4])
    assert np.allclose(got["recall"], [0.5, 0.5, 1, 1])


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_average_precision():
    y, chance = [0, 1, 0, 1], [0.2, 0.9, 0.7, 0.4]
    got = ex.average_precision(y, chance)
    assert got is not None, "average_precision() returned nothing."
    assert abs(got - (1 + 2 / 3) / 2) < 1e-9, "Take the precision only at the rows that bounced, then the mean."
    rng = np.random.default_rng(3)
    chance = rng.permutation(500) / 500
    y = (rng.random(500) < chance).astype(int)
    assert abs(ex.average_precision(y, chance) - average_precision_score(y, chance)) < 1e-9, "It should agree with scikit-learn."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_compare():
    emis = pd.read_csv(DATA / "luit" / "emi_features.csv")
    train = emis[emis["due_date"] < "2026-05-01"]
    valid = emis[(emis["due_date"] >= "2026-05-01") & (emis["due_date"] < "2026-08-01")]
    got = ex.compare(train, valid)
    assert got is not None, "compare() returned nothing."
    assert list(got) == ["luck", "rule", "model"]
    assert got["luck"] == 0.13 and got["rule"] == 0.34
    assert 0.38 <= got["model"] <= 0.50, "Use the chance of a bounce from predict_proba, not the 0 and 1 from predict."
