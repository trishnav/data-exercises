import pytest
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from helpers import DATA, load

ex = load(__file__, "errors")

ACTUAL = np.array([100.0, 200, 300, 400])
PREDICTED = np.array([110.0, 190, 300, 480])


def house_predictions():
    houses = pd.read_csv(DATA / "houses" / "california_houses.csv")
    train, test = train_test_split(houses, test_size=0.2, random_state=42)
    model = LinearRegression().fit(train[["median_income"]], train["median_house_value"])
    return test["ocean_proximity"], test["median_house_value"], model.predict(test[["median_income"]])


def test_q1_mae():
    got = ex.mae(ACTUAL, PREDICTED)
    assert got is not None, "mae() returned nothing. Replace `pass` with your code and return the answer."
    assert got == 25


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_rmse():
    got = ex.rmse(ACTUAL, PREDICTED)
    assert got is not None, "rmse() returned nothing."
    assert abs(got - np.sqrt(1650)) < 1e-9, "Square the errors, take the mean, then take the square root."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_r_squared():
    got = ex.r_squared(ACTUAL, PREDICTED)
    assert got is not None, "r_squared() returned nothing."
    assert abs(got - 0.868) < 1e-9
    assert ex.r_squared(ACTUAL, np.full(4, 250.0)) == 0, "Always guessing the mean gives exactly 0."
    assert ex.r_squared(ACTUAL, ACTUAL) == 1
    assert ex.r_squared(ACTUAL, ACTUAL[::-1]) < 0, "A model that is worse than the mean gets a negative number."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_lean():
    assert ex.lean(ACTUAL, PREDICTED) == "too high"
    assert ex.lean(PREDICTED, ACTUAL) == "too low"
    assert ex.lean(np.array([1.0, 3]), np.array([2.0, 2])) == "balanced"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_share_within():
    assert ex.share_within(ACTUAL, PREDICTED, 10) == 75.0, "An error of exactly 10 percent counts as within 10 percent."
    assert ex.share_within(ACTUAL, PREDICTED, 5) == 50.0
    _, actual, predicted = house_predictions()
    assert 34 < ex.share_within(actual, predicted, 20) < 40


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_scorecard():
    assert ex.scorecard(ACTUAL, PREDICTED) == {"mae": 25.0, "rmse": 40.6, "r2": 0.868}


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_errors_by_group():
    groups = pd.Series(["north", "south", "north", "south"])
    got = ex.errors_by_group(groups, pd.Series(ACTUAL), PREDICTED)
    assert got is not None, "errors_by_group() returned nothing."
    assert list(got.columns) == ["group", "rows", "mae"]
    assert got.values.tolist() == [["south", 2, 45.0], ["north", 2, 5.0]], "The worst group comes first."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_worst_group():
    groups = pd.Series(["a", "a", "b", "a"])
    actual, predicted = pd.Series([1.0, 2, 3, 4]), np.array([2.0, 3, 90, 5])
    assert ex.worst_group(groups, actual, predicted, smallest=1) == "b"
    assert ex.worst_group(groups, actual, predicted, smallest=2) == "a", "Leave out groups with too few rows."
    assert ex.worst_group(*house_predictions()) == "NEAR BAY"
