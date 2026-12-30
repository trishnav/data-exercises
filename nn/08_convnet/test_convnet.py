import pytest
import copy
import functools
import gzip

import numpy as np
import torch
from helpers import DATA, load

ex = load(__file__, "convnet")


def digits(name, n):
    """The first n pictures of "train" or "t10k" as an array, and their labels as a tensor."""
    with gzip.open(DATA / "digits" / f"{name}-images-idx3-ubyte.gz") as f:
        images = np.frombuffer(f.read(), np.uint8, offset=16).reshape(-1, 28, 28)[:n]
    with gzip.open(DATA / "digits" / f"{name}-labels-idx1-ubyte.gz") as f:
        labels = np.frombuffer(f.read(), np.uint8, offset=8)[:n]
    return images, torch.tensor(labels, dtype=torch.int64)


@functools.cache
def trained():
    """Your network, trained on 3,000 pictures."""
    torch.manual_seed(0)
    images, y = digits("train", 3000)
    model = ex.make_convnet()
    loss = ex.train(model, ex.prepare(images), y)
    return model, loss


def test_q1_prepare():
    images, _ = digits("t10k", 5)
    got = ex.prepare(images)
    assert got is not None, "prepare() returned nothing. Replace `pass` with your code and return the tensor."
    assert got.shape == (5, 1, 28, 28), f"Expected the shape (5, 1, 28, 28), got {tuple(got.shape)}. unsqueeze(1) adds the channel."
    assert got.dtype == torch.float32
    assert got.min() == 0 and got.max() == 1, "Divide the pixels by 255."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_flat_size():
    got = ex.flat_size(28, 2, 16)
    assert got is not None, "flat_size() returned nothing."
    assert got == 784, "28 becomes 14, then 7. So 7 x 7 x 16 numbers are left."
    assert ex.flat_size(28, 3, 32) == 288, "Half of 7 is rounded down to 3."
    assert ex.flat_size(64, 1, 4) == 4096


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_make_convnet():
    model = ex.make_convnet()
    assert model is not None, "make_convnet() returned nothing."
    assert model(torch.zeros(2, 1, 28, 28)).shape == (2, 10)
    assert sum(p.numel() for p in model.parameters()) == 9098, "80 + 1,168 + 7,850 parameters."
    kinds = [type(part).__name__ for part in model.modules()]
    assert kinds.count("Conv2d") == 2 and kinds.count("MaxPool2d") == 2 and kinds.count("ReLU") == 2
    assert "Softmax" not in kinds, "Return the raw scores. CrossEntropyLoss does the softmax."
    assert ex.make_convnet(4, 12)(torch.zeros(1, 1, 28, 28)).shape == (1, 10), "It must work for other numbers of filters."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_train():
    model, loss = trained()
    assert loss is not None, "train() returned nothing."
    assert isinstance(loss, float), "Return a plain number."
    assert loss < 0.5, f"The loss is {loss:.2f} after 5 epochs. A new network starts at about 2.30."
    one = ex.make_convnet()
    before = copy.deepcopy(one.state_dict())
    images, y = digits("train", 64)
    ex.train(one, ex.prepare(images), y, epochs=1, rate=0.0)
    assert all(torch.equal(before[k], one.state_dict()[k]) for k in before), "Use `rate` as the learning rate."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_read_digits():
    model, _ = trained()
    images, y = digits("t10k", 2000)
    got = ex.read_digits(model, ex.prepare(images))
    assert got is not None, "read_digits() returned nothing."
    digit, sure = got
    assert digit.shape == (2000,) and sure.shape == (2000,)
    assert sure.max() <= 1.000001 and sure.min() > 0.0999, "The biggest of ten shares lies between 0.1 and 1."
    assert not sure.requires_grad, "Use torch.no_grad() for predictions."
    right = (digit == y).float().mean().item()
    assert right > 0.88, f"Only {right:.1%} right on new pictures. Expected more than 88%."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_most_confused():
    y = torch.tensor([4, 4, 4, 9, 7, 1])
    got = ex.most_confused(y, torch.tensor([9, 9, 4, 4, 1, 1]))
    assert got is not None, "most_confused() returned nothing."
    assert tuple(got) == (4, 9, 2), f"A 4 was read as a 9 twice. You returned {got}."
    assert ex.most_confused(y, y) is None, "Return None when there are no mistakes."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_send_to_human():
    y, digit = torch.tensor([1, 2, 3, 4]), torch.tensor([1, 2, 3, 9])
    got = ex.send_to_human(y, digit, torch.tensor([0.9, 0.8, 0.95, 0.5]), 0.8)
    assert got is not None, "send_to_human() returned nothing."
    np.testing.assert_allclose(got, [0.25, 1.0], atol=1e-6, err_msg="Only values below the cutoff go to a person.")
    model, _ = trained()
    images, y = digits("t10k", 2000)
    digit, sure = ex.read_digits(model, ex.prepare(images))
    everyone = (digit == y).float().mean().item()
    checked, right = ex.send_to_human(y, digit, sure, 0.9)
    assert 0 < checked < 0.7
    assert right > everyone, "The answers the model is sure about should be better than the average."
