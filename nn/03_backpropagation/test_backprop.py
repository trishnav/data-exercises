import pytest
import gzip

import numpy as np
from helpers import DATA, load

ex = load(__file__, "backprop")


def digits(name, n):
    """The first n pictures of "train" or "t10k" and their labels."""
    with gzip.open(DATA / "digits" / f"{name}-images-idx3-ubyte.gz") as f:
        images = np.frombuffer(f.read(), np.uint8, offset=16).reshape(-1, 28, 28)
    with gzip.open(DATA / "digits" / f"{name}-labels-idx1-ubyte.gz") as f:
        labels = np.frombuffer(f.read(), np.uint8, offset=8)
    return images[:n], labels[:n]


def loss(X, y, W1, b1, W2, b2):
    scores = np.maximum(0, X @ W1 + b1) @ W2 + b2
    scores = scores - scores.max(axis=1, keepdims=True)
    return -(scores[np.arange(len(y)), y] - np.log(np.exp(scores).sum(axis=1))).mean()


def test_q1_tiny_gradients():
    got = ex.tiny_gradients(x=2, y=1, w1=0.5, b1=0, w2=3, b2=0)
    assert got is not None, "tiny_gradients() returned nothing. Replace `pass` with your code and return the dictionary."
    assert got == {"w1": 24, "b1": 12, "w2": 4, "b2": 4}, f"These are the numbers from the lesson. You returned {got}."
    asleep = ex.tiny_gradients(x=2, y=1, w1=-0.5, b1=0, w2=3, b2=0)
    assert asleep["w1"] == 0 and asleep["b1"] == 0, "When z is negative, relu gives 0 and passes no blame back."
    assert asleep["b2"] == -2


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_numerical_gradient():
    w = np.array([1.0, -2.0, 3.0])
    got = ex.numerical_gradient(lambda v: (v ** 2).sum(), w)
    assert got is not None, "numerical_gradient() returned nothing."
    np.testing.assert_allclose(got, [2, -4, 6], atol=1e-6, err_msg="The slope of v squared is 2 times v.")
    assert w.tolist() == [1, -2, 3], "Do not change w. Nudge a copy."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_one_hot():
    got = ex.one_hot(np.array([2, 0, 2]), 4)
    assert got is not None, "one_hot() returned nothing."
    np.testing.assert_array_equal(got, [[0, 0, 1, 0], [1, 0, 0, 0], [0, 0, 1, 0]])


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_backward():
    rng = np.random.default_rng(3)
    X, y = rng.normal(size=(6, 4)), np.array([0, 1, 2, 2, 1, 0])
    weights = [rng.normal(size=(4, 5)), rng.normal(size=5), rng.normal(size=(5, 3)), rng.normal(size=3)]
    got = ex.backward(X, y, *weights)
    assert got is not None, "backward() returned nothing."
    assert len(got) == 4, "Return four things: dW1, db1, dW2, db2."
    for name, w, g in reversed(list(zip(["dW1", "db1", "dW2", "db2"], weights, got))):
        assert np.shape(g) == w.shape, f"{name} must have the shape of its weights, {w.shape}. Yours is {np.shape(g)}."
        check = np.zeros(w.shape)
        for i in np.ndindex(w.shape):
            old = w[i]
            w[i] = old + 1e-5
            up = loss(X, y, *weights)
            w[i] = old - 1e-5
            check[i] = (up - loss(X, y, *weights)) / 2e-5
            w[i] = old
        np.testing.assert_allclose(g, check, atol=1e-6, err_msg=f"{name} does not match the slopes found by nudging.")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_train():
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]] * 5, dtype=float)
    y = np.array([0, 1, 1, 0] * 5)
    weights = ex.train(X, y, 2, hidden=16, steps=2000)
    assert weights is not None, "train() returned nothing."
    assert [w.shape for w in weights] == [(2, 16), (16,), (16, 2), (2,)]
    assert loss(X, y, *weights) < 0.1, "The network should learn XOR. Do you subtract rate x slope at every step?"
    again = ex.train(X, y, 2, hidden=16, steps=2000)
    np.testing.assert_array_equal(weights[0], again[0], "Use the seed, so that you get the same network each time.")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_predict():
    weights = np.array([[1.0, 0.0], [0.0, 1.0]]), np.zeros(2), np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0]]), np.array([0, 0, 0.5])
    got = ex.predict(np.array([[3.0, 1.0], [1.0, 2.0], [-1.0, -1.0]]), weights)
    assert got is not None, "predict() returned nothing."
    assert list(got) == [0, 1, 2]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_digit_accuracy():
    got = ex.digit_accuracy(*digits("train", 2000), *digits("t10k", 1000))
    assert got is not None, "digit_accuracy() returned nothing."
    assert 0.8 < got < 0.95, f"Expected between 80% and 95%, got {got:.1%}. Did you divide the pixels by 255?"
