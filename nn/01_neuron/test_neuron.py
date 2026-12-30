import pytest
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from helpers import DATA, load

ex = load(__file__, "neuron")


def test_q1_weighted_sum():
    got = ex.weighted_sum(np.array([2, 3]), np.array([0.5, -1]), 1)
    assert got is not None, "weighted_sum() returned nothing. Replace `pass` with your code and return the answer."
    assert abs(got + 1) < 1e-9, f"2 x 0.5 + 3 x (-1) + 1 is -1, you returned {got}."
    assert abs(ex.weighted_sum(np.array([1, 1, 1]), np.array([1, 2, 3]), 0) - 6) < 1e-9


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_sigmoid():
    got = ex.sigmoid(0)
    assert got is not None, "sigmoid() returned nothing."
    assert got == 0.5, "A weighted sum of 0 means no opinion, so the answer is 0.5."
    assert abs(ex.sigmoid(-1) - 0.2689) < 0.0001
    np.testing.assert_allclose(ex.sigmoid(np.array([-20.0, 0.0, 20.0])), [0, 0.5, 1], atol=1e-6)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_relu():
    assert ex.relu(-7) == 0
    assert ex.relu(1.5) == 1.5
    z = np.array([-2.0, 0.0, 3.0])
    np.testing.assert_array_equal(ex.relu(z), [0, 0, 3], "relu() must work on a whole array too.")
    assert z.tolist() == [-2, 0, 3], "Do not change the array you were given."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_neuron():
    x, w = np.array([2, 3]), np.array([0.5, -1])
    assert ex.neuron(x, w, 1, ex.relu) == 0
    assert abs(ex.neuron(x, w, 1, ex.sigmoid) - 0.2689) < 0.0001
    assert ex.neuron(x, w, 1, abs) == 1, "Call the function that arrives as `activation`, whatever it is."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_neuron_on_table():
    X = np.array([[2, 3], [0, 0], [4, 1]])
    got = ex.neuron_on_table(X, np.array([0.5, -1]), 1)
    assert got is not None, "neuron_on_table() returned nothing."
    assert got.shape == (3,), f"Three rows should give three outputs. Your shape is {got.shape}."
    np.testing.assert_allclose(got, [0.2689, 0.7311, 0.8808], atol=1e-4)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_borrow_weights():
    rng = np.random.default_rng(0)
    X = rng.normal(size=(300, 2))
    y = (X[:, 0] - X[:, 1] + rng.normal(size=300) > 0).astype(int)
    got = ex.borrow_weights(X, y)
    assert got is not None, "borrow_weights() returned nothing."
    w, b = got
    assert np.shape(w) == (2,), f"w should hold one weight per input, with the shape (2,). Yours is {np.shape(w)}."
    assert np.shape(b) == (), "b should be one number, not an array."
    library = LogisticRegression(max_iter=1000).fit(X, y).predict_proba(X)[:, 1]
    np.testing.assert_allclose(ex.neuron_on_table(X, w, b), library, atol=1e-6, err_msg="Your neuron and scikit-learn should agree.")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_exactly_one():
    got = {(a, b): ex.exactly_one(a, b) for a in (0, 1) for b in (0, 1)}
    assert got == {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}, f"You returned {got}"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_riskiest():
    emis = pd.read_csv(DATA / "luit" / "emi_features.csv")
    before = list(emis.columns)
    got = ex.riskiest(emis, 200)
    assert got is not None, "riskiest() returned nothing."
    assert len(got) == 200 and len(set(got)) == 200, "Return 200 different emi_id values."
    assert list(emis.columns) == before, "Do not change the table you were given."
    chosen = emis.set_index("emi_id").loc[list(got), "bounced"].mean()
    assert chosen > 2.5 * emis["bounced"].mean(), f"Only {chosen:.0%} of your EMIs bounced. Did you sort from high to low?"
    assert list(ex.riskiest(emis, 5)) == list(got)[:5], "The highest chance comes first."
