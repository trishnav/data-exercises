import pytest
import numpy as np
import pandas as pd
from helpers import DATA, load

ex = load(__file__, "interview")


def test_q1_precision_recall():
    got = ex.precision_recall([1, 1, 1, 0, 0], [1, 0, 1, 1, 0])
    assert got is not None, "precision_recall() returned nothing. Replace `pass` with your code and return the tuple."
    assert np.allclose(got, (2 / 3, 2 / 3))
    assert np.allclose(ex.precision_recall([1, 0, 0, 0], [1, 1, 1, 1]), (0.25, 1.0)), "Precision comes first."
    assert tuple(ex.precision_recall([1, 0], [0, 0])) == (0, 0), "Nobody was flagged: return 0.0 for precision."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_split():
    x = np.arange(40).reshape(20, 2)
    y = np.arange(20)
    got = ex.split(x, y, 0.25, seed=1)
    assert got is not None, "split() returned nothing."
    x_train, x_test, y_train, y_test = got
    assert x_train.shape == (15, 2) and len(x_test) == len(y_test) == 5
    assert sorted([*y_train, *y_test]) == list(range(20)), "Every row lands in exactly one part."
    assert (x_test[:, 0] == y_test * 2).all() and (x_train[:, 0] == y_train * 2).all(), "Shuffle x and y with the same order."
    assert sorted(y_test) != [0, 1, 2, 3, 4] and sorted(y_test) != [15, 16, 17, 18, 19], "Shuffle before you cut."
    assert (ex.split(x, y, 0.25, seed=1)[3] == y_test).all(), "The same seed must give the same split."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_scale():
    train, test = np.array([[1.0, 5.0], [3.0, 5.0]]), np.array([[5.0, 6.0]])
    got = ex.scale(train, test)
    assert got is not None, "scale() returned nothing."
    assert np.allclose(got[0], [[-1, 0], [1, 0]]), "If a column never changes, divide it by 1."
    assert np.allclose(got[1], [[3, 1]]), "Use the mean and spread of the training rows for the test rows too. Everything else is a leak."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_gini():
    got = ex.gini([0, 0, 1, 1])
    assert got is not None, "gini() returned nothing."
    assert abs(got - 0.5) < 1e-9
    assert ex.gini([1, 1, 1]) == 0
    assert abs(ex.gini([1, 0, 0, 0]) - 0.375) < 1e-9
    assert ex.gini([]) == 0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_best_cut():
    got = ex.best_cut([600, 640, 700, 720, 760], [1, 1, 0, 0, 0])
    assert got is not None, "best_cut() returned nothing."
    assert np.allclose(got, (670, 0)), "Try the middle between each two neighbouring values."
    assert np.allclose(ex.best_cut([3, 1, 2, 4], [0, 1, 0, 1]), (1.5, 1 / 3), atol=0.001), "Weigh each side by its number of rows. x may be unsorted."
    assert ex.best_cut([5, 5], [0, 1]) is None, "With one single value there is no cut."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_fit_line():
    x = np.array([0.0, 1.0, 2.0, 3.0])
    got = ex.fit_line(x, 2 * x + 1)
    assert got is not None, "fit_line() returned nothing."
    assert np.allclose(got, (2, 1), atol=0.01)
    y = np.array([1.0, 2.0, 2.0, 5.0])
    assert np.allclose(ex.fit_line(x, y), np.polyfit(x, y, 1), atol=0.01)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_auc():
    got = ex.auc([1, 0, 1, 0], [0.9, 0.1, 0.4, 0.5])
    assert got is not None, "auc() returned nothing."
    assert abs(got - 0.75) < 1e-9
    assert ex.auc([1, 1, 0], [0.8, 0.7, 0.1]) == 1
    assert ex.auc([1, 0, 0], [0.5, 0.5, 0.5]) == 0.5, "A tie counts as half."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_leak_suspects():
    small = pd.DataFrame({"y": [1, 1, 0, 0], "a": [0, 0, 5, 5], "b": [1, 0, 1, 0], "c": list("wxyz")})
    got = ex.leak_suspects(small, "y")
    assert got is not None, "leak_suspects() returned nothing."
    assert got == ["a"], "A column where low values mean 1 is just as suspicious."
    calls = pd.read_csv(DATA / "bank" / "bank_calls.csv").sample(4000, random_state=0)
    calls["said_yes"] = (calls["y"] == "yes").astype(int)
    assert ex.leak_suspects(calls, "said_yes", limit=0.78) == ["duration"]
