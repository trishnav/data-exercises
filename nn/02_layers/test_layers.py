import pytest
import gzip

import numpy as np
from helpers import DATA, load

ex = load(__file__, "layers")


def digits(n):
    """The first n test pictures of MNIST and their labels."""
    with gzip.open(DATA / "digits" / "t10k-images-idx3-ubyte.gz") as f:
        images = np.frombuffer(f.read(), np.uint8, offset=16).reshape(-1, 28, 28)
    with gzip.open(DATA / "digits" / "t10k-labels-idx1-ubyte.gz") as f:
        labels = np.frombuffer(f.read(), np.uint8, offset=8)
    return images[:n], labels[:n]


def test_q1_count_parameters():
    got = ex.count_parameters([2, 3, 1])
    assert got is not None, "count_parameters() returned nothing. Replace `pass` with your code and return the answer."
    assert got == 13, f"[2, 3, 1] has 6 + 3 parameters in the hidden layer and 3 + 1 in the output layer. You returned {got}."
    assert ex.count_parameters([4, 8, 3]) == 67
    assert ex.count_parameters([784, 16, 16, 10]) == 13002, "It must work for more than one hidden layer."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_layer():
    X = np.array([[1.0, 2.0], [0.0, 1.0], [3.0, 0.0]])
    W = np.array([[1.0, 0.0, 2.0, -1.0], [0.5, 1.0, 0.0, 1.0]])
    got = ex.layer(X, W, np.array([0.0, 1.0, 0.0, 10.0]))
    assert got is not None, "layer() returned nothing."
    assert got.shape == (3, 4), f"3 examples and 4 neurons give the shape (3, 4). Yours is {got.shape}."
    np.testing.assert_allclose(got[0], [2, 3, 2, 11])


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_softmax():
    got = ex.softmax(np.array([[2.0, 1.0, 0.0], [0.0, 0.0, 0.0]]))
    assert got is not None, "softmax() returned nothing."
    np.testing.assert_allclose(got[0], [0.6652, 0.2447, 0.0900], atol=1e-4)
    np.testing.assert_allclose(got.sum(axis=1), 1, err_msg="Every row must add up to 1.")
    big = ex.softmax(np.array([[1000.0, 1000.0], [0.0, -1000.0]]))
    np.testing.assert_allclose(big, [[0.5, 0.5], [1, 0]], atol=1e-9, err_msg="Take the biggest score of each row away first.")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_forward():
    X = np.array([[1.0, 2.0], [-1.0, 0.0]])
    W1, b1 = np.array([[1.0, -1.0], [1.0, 0.0]]), np.array([0.0, 0.0])
    W2, b2 = np.array([[1.0, 0.0], [0.0, 1.0]]), np.array([0.0, 0.0])
    got = ex.forward(X, W1, b1, W2, b2)
    assert got is not None, "forward() returned nothing."
    np.testing.assert_allclose(got, [[0.9526, 0.0474], [0.2689, 0.7311]], atol=1e-4, err_msg="Is relu between the two layers?")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_starting_weights():
    got = ex.starting_weights([784, 16, 10])
    assert got is not None, "starting_weights() returned nothing."
    assert [(W.shape, b.shape) for W, b in got] == [((784, 16), (16,)), ((16, 10), (10,))]
    W, b = got[0]
    assert np.all(b == 0), "The biases start at 0."
    assert 0.009 < W.std() < 0.011, f"The weights should have a spread of 0.01. Yours is {W.std():.4f}."
    assert abs(W.mean()) < 0.001
    np.testing.assert_array_equal(W, ex.starting_weights([784, 16, 10])[0][0], "The same seed gives the same weights.")
    assert not np.allclose(W, ex.starting_weights([784, 16, 10], seed=1)[0][0]), "Use the seed."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_accuracy():
    P = np.array([[0.7, 0.2, 0.1], [0.1, 0.1, 0.8], [0.4, 0.5, 0.1], [0.3, 0.3, 0.4]])
    got = ex.accuracy(P, np.array([0, 2, 0, 2]))
    assert got is not None, "accuracy() returned nothing."
    assert got == 0.75


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_cross_entropy():
    P = np.array([[0.7, 0.2, 0.1], [0.1, 0.1, 0.8]])
    got = ex.cross_entropy(P, np.array([0, 2]))
    assert got is not None, "cross_entropy() returned nothing."
    assert abs(got - 0.2899) < 1e-4, f"Use the natural logarithm, np.log. Expected about 0.2899, got {got:.4f}."
    assert abs(ex.cross_entropy(P, np.array([1, 0])) - 1.956) < 1e-3, "Wrong answers must cost more."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_before_training():
    images, labels = digits(2000)
    got = ex.before_training(images, labels)
    assert got is not None, "before_training() returned nothing."
    assert set(got) == {"accuracy", "loss"}
    assert 2.25 < got["loss"] < 2.35, f"Ten equal shares cost -log(0.1), about 2.30. Your loss is {got['loss']:.2f}. Did you divide the pixels by 255?"
    many = np.mean([ex.before_training(images, labels, seed=s)["accuracy"] for s in range(8)])
    assert 0.03 < many < 0.2, "Without training, the network can only guess: about 1 in 10."
