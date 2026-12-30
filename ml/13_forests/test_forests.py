import pytest
import numpy as np
import pandas as pd
from helpers import DATA, load
from sklearn.metrics import average_precision_score
from sklearn.tree import DecisionTreeClassifier

ex = load(__file__, "forests")


def make_rows(n, seed):
    """Invented rows: the first two columns matter, the other four are noise."""
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(n, 6))
    y = (X[:, 0] + X[:, 1] + rng.normal(size=n) * 1.5 > 1).astype(int)
    return X, y


def test_q1_average_vote():
    got = ex.average_vote([[0.2, 0.9], [0.4, 0.5]])
    assert got is not None, "average_vote() returned nothing. Replace `pass` with your code and return the answer."
    assert np.allclose(got, [0.3, 0.7]), "Return one mean per row, not one mean for everything."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_bootstrap():
    got = ex.bootstrap(1000, np.random.default_rng(0))
    assert got is not None, "bootstrap() returned nothing."
    assert len(got) == 1000 and min(got) >= 0 and max(got) <= 999
    assert len(set(got)) < 1000, "Draw with repeats: some rows come twice."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_left_out_share():
    got = ex.left_out_share(20000, np.random.default_rng(0))
    assert got is not None, "left_out_share() returned nothing."
    assert 0.35 < got < 0.39, f"Expected about 0.37, got {got}."
    assert ex.left_out_share(1, np.random.default_rng(0)) == 0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_grow_forest():
    X, y = make_rows(600, 1)
    forest = ex.grow_forest(X, y, 5)
    assert forest is not None, "grow_forest() returned nothing."
    assert len(forest) == 5 and all(isinstance(tree, DecisionTreeClassifier) for tree in forest)
    assert all(tree.max_features == "sqrt" and tree.min_samples_leaf == 20 for tree in forest)
    chances = [tuple(tree.predict_proba(X)[:, 1]) for tree in forest]
    assert len(set(chances)) == 5, "Every tree should be different. Draw a new sample for each one."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_forest_chance():
    X, y = make_rows(1500, 2)
    X_new, y_new = make_rows(1500, 3)
    forest = ex.grow_forest(X, y, 40)
    got = ex.forest_chance(forest, X_new)
    assert got is not None, "forest_chance() returned nothing."
    assert got.shape == (1500,) and got.min() >= 0 and got.max() <= 1
    alone = np.mean([average_precision_score(y_new, tree.predict_proba(X_new)[:, 1]) for tree in forest])
    assert average_precision_score(y_new, got) > alone + 0.03, "The forest should beat its average tree."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_boost():
    X, y = np.array([[1], [2], [3], [4]]), np.array([10, 10, 20, 20])
    got = ex.boost(X, y, 0, 0.5)
    assert got is not None, "boost() returned nothing."
    assert np.allclose(got, 15), "Before the first round, predict the mean for every row."
    assert np.allclose(ex.boost(X, y, 1, 0.5), [12.5, 12.5, 17.5, 17.5]), "One round takes away half of the error here."
    assert np.allclose(ex.boost(X, y, 2, 0.5), [11.25, 11.25, 18.75, 18.75]), "Round 2 learns the errors that round 1 left."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_compare_models():
    emis = pd.read_csv(DATA / "luit" / "emi_features.csv")
    train = emis[emis["due_date"] < "2026-05-01"]
    valid = emis[(emis["due_date"] >= "2026-05-01") & (emis["due_date"] < "2026-08-01")]
    got = ex.compare_models(train, valid)
    assert got is not None, "compare_models() returned nothing."
    assert list(got) == ["logistic", "tree", "forest", "boosting"]
    assert all(0.2 < score < 0.55 for score in got.values()), f"Score the chance of a bounce with average precision. Got {got}."
    assert got["forest"] > got["tree"] and got["boosting"] > got["tree"], "Many trees should beat one small tree."
