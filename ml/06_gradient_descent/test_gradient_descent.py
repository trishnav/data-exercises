import pytest
import numpy as np
import pandas as pd
from helpers import DATA, load

ex = load(__file__, "gradient_descent")

X, Y = np.array([1.0, 2, 3]), np.array([2.0, 4, 6])


def test_q1_gradient_one():
    got = ex.gradient_one(X, Y, 0)
    assert got is not None, "gradient_one() returned nothing. Replace `pass` with your code and return the answer."
    assert abs(got + 56 / 3) < 1e-9
    assert ex.gradient_one(X, Y, 2) == 0, "At the best weight the slope is 0."
    assert ex.gradient_one(X, Y, 3) > 0, "When the weight is too big, the slope is positive."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_one_step():
    got = ex.one_step(X, Y, 0, 0.03)
    assert got is not None, "one_step() returned nothing."
    assert abs(got - 0.56) < 1e-9, "Go against the slope: subtract the rate times the gradient."
    assert ex.one_step(X, Y, 3, 0.03) < 3


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_walk():
    got = ex.walk(X, Y, 0.03, 3)
    assert got is not None, "walk() returned nothing."
    assert len(got) == 3, "One weight for each step. Leave out the starting weight 0."
    assert np.allclose(got, [0.56, 0.9632, 1.253504])
    assert abs(ex.walk(X, Y, 0.05, 100)[-1] - 2) < 1e-6


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_gradients():
    got = ex.gradients(X, Y, 0, 0)
    assert got is not None, "gradients() returned nothing."
    assert np.allclose(got, (-56 / 3, -8)), "Return the slope for the weight first, then the slope for the bias."
    assert np.allclose(ex.gradients(X, Y, 1, 2), (-4 / 3, 0))


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_descend():
    weight, bias = ex.descend(X, Y, 0.1, 1)
    assert np.allclose((weight, bias), (56 / 30, 0.8)), "Work out both slopes before you change the weight or the bias."
    assert np.allclose(ex.descend(X, 3 * X + 5, 0.1, 2000), (3, 5), atol=0.001)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_scale():
    scaled, mean, spread = ex.scale(np.array([10.0, 20, 30]))
    assert mean == 20 and abs(spread - 8.16496580927726) < 1e-9, "Use x.std() of the NumPy array."
    assert np.allclose(scaled, [-1.2247449, 0, 1.2247449])


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_fit():
    assert np.allclose(ex.fit(np.array([1000.0, 2000, 4000]), np.array([70.0, 120, 220])), (0.05, 20))
    houses = pd.read_csv(DATA / "houses" / "california_houses.csv")
    weight, bias = ex.fit(houses["median_income"].to_numpy(), houses["median_house_value"].to_numpy())
    assert abs(weight - 41793.85) < 1 and abs(bias - 45085.58) < 1, "You should land on the same line as scikit-learn."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_verdict():
    assert ex.verdict(X, Y, 0.05) == "good"
    assert ex.verdict(X, Y, 0.0001) == "too slow"
    assert ex.verdict(X, Y, 0.5) == "explodes"
