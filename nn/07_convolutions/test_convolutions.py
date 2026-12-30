import pytest
import gzip

import numpy as np
import torch
from helpers import DATA, load

ex = load(__file__, "convolutions")
IMAGES = DATA / "digits" / "t10k-images-idx3-ubyte.gz"
LABELS = DATA / "digits" / "t10k-labels-idx1-ubyte.gz"

STEP = np.array([[0, 0, 9, 9], [0, 0, 9, 9], [0, 0, 9, 9], [0, 0, 9, 9]])


def read(path, offset):
    with gzip.open(path) as f:
        return np.frombuffer(f.read(), np.uint8, offset=offset)


def test_q1_read_images():
    got = ex.read_images(IMAGES)
    assert got is not None, "read_images() returned nothing. Replace `pass` with your code and return the array."
    assert got.shape == (10000, 28, 28), f"Expected the shape (10000, 28, 28), got {got.shape}. Did you skip the first 16 bytes?"
    np.testing.assert_array_equal(got[0], read(IMAGES, 16)[:784].reshape(28, 28))


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_one_step():
    got = ex.one_step(np.array([[1, 2], [3, 4]]), np.array([[1, 0], [0, -1]]))
    assert got is not None, "one_step() returned nothing."
    assert got == -3, "1 x 1 + 2 x 0 + 3 x 0 + 4 x (-1) is -3."
    assert ex.one_step(STEP[:3, :3], ex.VERTICAL) == 27


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_pad():
    a = np.array([[1, 2], [3, 4]])
    got = ex.pad(a, 1)
    assert got is not None, "pad() returned nothing."
    np.testing.assert_array_equal(got, [[0, 0, 0, 0], [0, 1, 2, 0], [0, 3, 4, 0], [0, 0, 0, 0]])
    np.testing.assert_array_equal(ex.pad(a, 0), a, "A border of 0 changes nothing.")
    assert ex.pad(np.ones((2, 5)), 2).shape == (6, 9)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_output_size():
    got = ex.output_size(28, 3)
    assert got is not None, "output_size() returned nothing."
    assert got == 26
    assert ex.output_size(28, 3, padding=1) == 28
    assert ex.output_size(28, 3, stride=2, padding=1) == 14, "A last step that does not fit is left out, so round down."
    assert ex.output_size(5, 5) == 1


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_convolve():
    got = ex.convolve(STEP, ex.VERTICAL)
    assert got is not None, "convolve() returned nothing."
    np.testing.assert_array_equal(got, [[27, 27], [27, 27]])
    np.testing.assert_array_equal(ex.convolve(STEP, ex.HORIZONTAL), np.zeros((2, 2)), "There is no horizontal edge here.")
    rng = np.random.default_rng(0)
    image, kernel = rng.normal(size=(9, 7)), rng.normal(size=(3, 3))
    for stride, padding in [(1, 0), (1, 1), (2, 0), (2, 1)]:
        want = torch.nn.functional.conv2d(torch.tensor(image)[None, None], torch.tensor(kernel)[None, None], stride=stride, padding=padding)
        got = ex.convolve(image, kernel, stride, padding)
        assert got.shape == tuple(want.shape[2:]), f"With stride {stride} and padding {padding} the shape should be {tuple(want.shape[2:])}, yours is {got.shape}."
        np.testing.assert_allclose(got, want[0, 0].numpy(), atol=1e-9, err_msg=f"Different from PyTorch with stride {stride} and padding {padding}.")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_max_pool():
    a = np.array([[1, 5, 2, 0], [3, 4, 0, 1], [0, 0, 7, 8], [0, -1, 9, 6]])
    got = ex.max_pool(a)
    assert got is not None, "max_pool() returned nothing."
    np.testing.assert_array_equal(got, [[5, 2], [0, 9]])
    assert ex.max_pool(np.zeros((28, 28))).shape == (14, 14)
    np.testing.assert_array_equal(ex.max_pool(-np.ones((3, 3)), 3), [[-1]])


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_most_upright():
    upright, flat = np.zeros((28, 28)), np.zeros((28, 28))
    upright[4:24, 13:15] = 255
    flat[13:15, 4:24] = 255
    images = np.array([flat] * 10 + [upright])
    got = ex.most_upright(images, np.array(list(range(10)) + [7]))
    assert got is not None, "most_upright() returned nothing."
    assert got == 7, "Add up the edges of all pictures of a digit. Only the 7 has an upright bar here."
    got = ex.most_upright(read(IMAGES, 16).reshape(-1, 28, 28)[:300], read(LABELS, 8)[:300])
    assert got == 1, "Which digit is little more than one upright line?"
