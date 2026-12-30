import pytest
import numpy as np
import pandas as pd
from helpers import DATA, load

ex = load(__file__, "maths")


def test_q1_line():
    got = ex.line(10, 3, 5)
    assert got is not None, "line() returned nothing. Replace `pass` with your code and return the answer."
    assert got == 35
    assert list(ex.line(np.array([0, 1, 2]), -2, 4)) == [4, 2, 0], "It should also work on a whole array."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_slope():
    assert ex.slope(1, 10, 3, 16) == 3
    assert ex.slope(3, 16, 1, 10) == 3, "The order of the two points must not matter."
    assert ex.slope(0, 8, 4, 6) == -0.5, "A line that goes down has a negative slope."
    assert ex.slope(0, 7, 5, 7) == 0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_slope_at():
    got = ex.slope_at(lambda x: x ** 2, 3)
    assert got is not None, "slope_at() returned nothing."
    assert abs(got - 6) < 0.01
    assert abs(ex.slope_at(lambda x: x ** 2, -1) + 2) < 0.01, "Left of the lowest point, the curve goes down."
    assert abs(ex.slope_at(lambda x: (x - 5) ** 2, 5)) < 0.01, "At the lowest point, the slope is 0."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_dot():
    assert ex.dot([1, 2, 3], [4, 5, 6]) == 32
    assert ex.dot([2, -1], [3, 6]) == 0
    a, b = np.array([0.5, 1.5, 2.0]), np.array([10, 20, 30])
    assert abs(ex.dot(a, b) - 95) < 1e-9


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_predict_all():
    got = ex.predict_all([[1, 0], [2, 1], [0, 3]], [10, 5], 100)
    assert got is not None, "predict_all() returned nothing."
    assert list(got) == [110, 125, 115], "One prediction for each row, with the bias added to every one."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_mean_squared_error():
    got = ex.mean_squared_error([10, 20, 30], [12, 20, 26])
    assert got is not None, "mean_squared_error() returned nothing."
    assert abs(got - 20 / 3) < 1e-9
    assert ex.mean_squared_error([5, 5], [5, 5]) == 0
    assert ex.mean_squared_error([0, 0], [-3, 3]) == 9, "Errors above and below must not cancel out."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_best_line():
    x, y = np.array([1, 2, 3]), np.array([3, 5, 7])
    assert ex.best_line(x, y, [(1, 1), (2, 1), (3, 0)]) == (2, 1)
    houses = pd.read_csv(DATA / "houses" / "california_houses.csv")
    income, value = houses["median_income"].to_numpy(), houses["median_house_value"].to_numpy()
    lines = [(0, 207000), (20000, 130000), (42000, 45000), (60000, 0)]
    assert ex.best_line(income, value, lines) == (42000, 45000)
