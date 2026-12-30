import pytest
import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge
from helpers import DATA, load

ex = load(__file__, "overfitting")

FEATURES = ["median_income", "latitude", "longitude"]
LABEL = "median_house_value"


def few_houses():
    houses = pd.read_csv(DATA / "houses" / "california_houses.csv").sample(2200, random_state=42)
    return houses[:200], houses[200:1200], houses[1200:]


def test_q1_powers():
    got = ex.powers(np.array([1, 2, 3]), 3)
    assert got is not None, "powers() returned nothing. Replace `pass` with your code and return the answer."
    assert np.asarray(got).tolist() == [[1, 1, 1], [2, 4, 8], [3, 9, 27]], "One row for each value, one column for each power."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_split_three():
    table = pd.DataFrame({"x": range(100)})
    got = ex.split_three(table)
    assert got is not None, "split_three() returned nothing."
    assert [len(part) for part in got] == [60, 20, 20], "Return train, validation, test. A quarter of 80 percent is 20 percent."
    assert sorted(pd.concat(got)["x"]) == list(range(100)), "Every row must be in exactly one part."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_build_model():
    x = np.linspace(-3, 3, 20).reshape(-1, 1)
    model = ex.build_model(2)
    assert model is not None, "build_model() returned nothing."
    model.fit(x, 5 * x[:, 0] ** 2 + 1)
    assert np.allclose(model.predict([[2.0], [10.0]]), [21, 501]), "Degree 2 must be able to follow a curve."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_errors_by_degree():
    train, validation, _ = few_houses()
    got = ex.errors_by_degree(train, validation, FEATURES, LABEL, [1, 2, 5])
    assert got is not None, "errors_by_degree() returned nothing."
    assert list(got.columns) == ["degree", "train", "validation"] and list(got["degree"]) == [1, 2, 5]
    assert got["train"].is_monotonic_decreasing, "On the training rows, more powers always look better."
    assert got["validation"].iloc[2] > 1.5 * got["validation"].iloc[1]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_best_degree():
    errors = pd.DataFrame({"degree": [1, 2, 3, 4], "train": [9.0, 7, 5, 1], "validation": [10.0, 8, 8, 30]})
    assert ex.best_degree(errors) == 2, "Look at validation. If two are equal, take the simpler model."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_diagnose():
    assert ex.diagnose(95, 96, 100) == "underfitting"
    assert ex.diagnose(30, 80, 100) == "overfitting"
    assert ex.diagnose(50, 55, 100) == "fine"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_build_ridge():
    model = ex.build_ridge(3, 7)
    assert model is not None, "build_ridge() returned nothing."
    last = model.steps[-1][1]
    assert isinstance(last, Ridge) and last.alpha == 7
    train, _, _ = few_houses()
    plain, ridge = ex.build_model(3).fit(train[FEATURES], train[LABEL]), model.fit(train[FEATURES], train[LABEL])
    assert np.abs(ridge.steps[-1][1].coef_).sum() < np.abs(plain.steps[-1][1].coef_).sum(), "Ridge keeps the weights smaller."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_choose_alpha():
    train, validation, test = few_houses()
    got = ex.choose_alpha(train, validation, test, FEATURES, LABEL, 5, [0.001, 10, 100000])
    assert got is not None, "choose_alpha() returned nothing."
    assert got[0] == 10
    assert 50000 < got[1] < 62000
    same = ex.choose_alpha(train, validation, validation, FEATURES, LABEL, 5, [10])
    other = ex.choose_alpha(train, validation, train, FEATURES, LABEL, 5, [10])
    assert other[1] < same[1], "Work out the last error on the third table, test."
