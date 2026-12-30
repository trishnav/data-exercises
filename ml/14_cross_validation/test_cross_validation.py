import pytest
import numpy as np
import pandas as pd
from helpers import DATA, load
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import KFold, cross_val_score
from sklearn.tree import DecisionTreeClassifier

ex = load(__file__, "cross_validation")


def emis():
    return pd.read_csv(DATA / "luit" / "emi_features.csv")


def test_q1_make_folds():
    got = ex.make_folds(6, 3)
    assert got is not None, "make_folds() returned nothing. Replace `pass` with your code and return the answer."
    assert [list(fold) for fold in got] == [[0, 1], [2, 3], [4, 5]]
    assert [len(fold) for fold in ex.make_folds(10, 3)] == [4, 3, 3], "The first folds take the rows that are left over."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_cross_validate():
    X, y = np.zeros((6, 1)), np.array([1, 1, 0, 0, 0, 0])
    got = ex.cross_validate(DummyClassifier(strategy="most_frequent"), X, y, 3)
    assert got is not None, "cross_validate() returned nothing."
    assert list(got) == [0, 1, 1], "The model must not see the exam fold while it learns."
    rng = np.random.default_rng(0)
    X = rng.normal(size=(200, 3))
    y = (X[:, 0] > 0.2).astype(int)
    tree = DecisionTreeClassifier(max_depth=2, random_state=0)
    assert np.allclose(ex.cross_validate(tree, X, y, 4), cross_val_score(tree, X, y, cv=KFold(4))), "It should agree with scikit-learn."
    assert not hasattr(tree, "tree_"), "Fit a clone, not the model you were given."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_month_folds():
    dates = pd.Series(["2026-01-05", "2026-01-05", "2026-02-05", "2026-03-05", "2026-03-05"], index=[9, 8, 7, 6, 5])
    got = ex.month_folds(dates, 2)
    assert got is not None, "month_folds() returned nothing."
    assert [(list(a), list(b)) for a, b in got] == [([0, 1], [2]), ([0, 1, 2], [3, 4])], "Learn from earlier months only, and return positions, not index labels."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_summary():
    got = ex.summary([0.2, 0.4])
    assert got is not None, "summary() returned nothing."
    assert tuple(got) == (0.3, 0.1)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_tune():
    table = emis()
    train = table[table["due_date"] < "2026-05-01"]
    folds = ex.month_folds(train["due_date"], 3)
    search = ex.tune(train, {"model__max_leaf_nodes": [4, 63], "model__max_iter": [20]}, folds)
    assert search is not None, "tune() returned nothing. Return the fitted search."
    assert set(search.best_params_) == {"model__max_leaf_nodes", "model__max_iter"} and search.n_splits_ == 3
    assert search.scoring == "average_precision"
    assert type(search.best_estimator_.named_steps["model"]).__name__ == "HistGradientBoostingClassifier"
    assert 0.2 < search.best_score_ < 0.45


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_final_exam():
    table, grid = emis(), {"model__max_leaf_nodes": [4, 8], "model__max_iter": [20]}
    got = ex.final_exam(table, "2026-08-01", grid)
    assert got is not None, "final_exam() returned nothing."
    assert list(got) == ["winner", "cv_score", "test_score", "rule_score"]
    assert got["winner"] in ("logistic", "boosting") and got["rule_score"] == 0.34
    assert 0.30 < got["cv_score"] < 0.50
    assert 0.40 < got["test_score"] < 0.54, "Score the chances on the rows from the first test day on."
    changed = table.copy()
    changed.loc[changed["due_date"] >= "2026-08-01", "bounced"] = 0
    changed.loc[changed.index[-1], "bounced"] = 1
    again = ex.final_exam(changed, "2026-08-01", grid)
    assert (again["winner"], again["cv_score"]) == (got["winner"], got["cv_score"]), "The test rows must not influence the choice."
