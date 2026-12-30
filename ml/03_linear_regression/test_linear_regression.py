import pytest
import numpy as np
import pandas as pd
from helpers import DATA, load

ex = load(__file__, "linear_regression")

TINY = pd.DataFrame({"income": [1.0, 2.0, 3.0, 4.0], "age": [10.0, 5.0, 30.0, 20.0]})
TINY["price"] = 50 * TINY["income"] + 2 * TINY["age"] + 7


def houses():
    return pd.read_csv(DATA / "houses" / "california_houses.csv")


def test_q1_predict():
    got = ex.predict(np.array([1, 2, 3]), 10, 5)
    assert got is not None, "predict() returned nothing. Replace `pass` with your code and return the answer."
    assert list(got) == [15, 25, 35]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_residuals():
    got = ex.residuals(np.array([100, 200]), np.array([90, 230]))
    assert got is not None, "residuals() returned nothing."
    assert list(got) == [10, -30], "A residual is actual minus predicted. It is positive when the model was too low."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_fit_line():
    got = ex.fit_line(np.array([1.0, 2, 3]), np.array([3.0, 5, 7]))
    assert got is not None, "fit_line() returned nothing. Return two values: weight, bias."
    assert np.allclose(got, (2, 1))
    assert np.allclose(ex.fit_line(np.array([1.0, 2, 3, 4]), np.array([2.0, 3, 5, 4])), (0.8, 1.5))
    h = houses()
    weight, bias = ex.fit_line(h["median_income"], h["median_house_value"])
    assert abs(weight - 41793.85) < 0.1 and abs(bias - 45085.58) < 0.1


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_fit_model():
    model = ex.fit_model(TINY, ["income", "age"], "price")
    assert model is not None, "fit_model() returned nothing. Return the trained model."
    assert np.allclose(model.coef_, [50, 2]) and np.isclose(model.intercept_, 7)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_read_weights():
    got = ex.read_weights(ex.fit_model(TINY, ["income", "age"], "price"), ["income", "age"])
    assert got == {"income": 50.0, "age": 2.0, "bias": 7.0}


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_effect():
    model = ex.fit_model(TINY, ["income", "age"], "price")
    area = pd.DataFrame({"income": [2.0], "age": [10.0]})
    assert ex.effect(model, area, "income", 1) == 50.0
    assert ex.effect(model, area, "age", -5) == -10.0
    assert area.loc[0, "income"] == 2.0, "Do not change the table you were given. Work on a copy."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_cheapest():
    small = pd.DataFrame({"income": [1.0, 2, 3, 4, 5], "price": [10.0, 20, 5, 40, 50]}, index=[7, 8, 9, 10, 11])
    got = ex.cheapest_for_their_income(small, ["income"], "price", n=1)
    assert got is not None, "cheapest_for_their_income() returned nothing."
    assert list(got.index) == [9] and got["residual"].iloc[0] < 0
    assert "residual" not in small.columns, "Do not change the table you were given."
    real = ex.cheapest_for_their_income(houses(), ["median_income", "housing_median_age"], "median_house_value")
    assert len(real) == 5 and real["residual"].is_monotonic_increasing, "The furthest below comes first."
    assert (real["residual"] < -300000).all()
