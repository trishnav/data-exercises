import pytest
import copy
import gzip

import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset
from helpers import DATA, load

ex = load(__file__, "training")


def digits(name, start, stop):
    """Pictures `start` to `stop` as rows of 784 numbers between 0 and 1, and their labels."""
    with gzip.open(DATA / "digits" / f"{name}-images-idx3-ubyte.gz") as f:
        images = np.frombuffer(f.read(), np.uint8, offset=16).reshape(-1, 784)[start:stop]
    with gzip.open(DATA / "digits" / f"{name}-labels-idx1-ubyte.gz") as f:
        labels = np.frombuffer(f.read(), np.uint8, offset=8)[start:stop]
    return torch.tensor(images / 255, dtype=torch.float32), torch.tensor(labels, dtype=torch.int64)


def test_q1_make_net():
    net = ex.make_net(32, 0.5)
    assert net is not None, "make_net() returned nothing. Replace `pass` with your code and return the network."
    assert [type(part).__name__ for part in net] == ["Linear", "ReLU", "Dropout", "Linear"]
    assert net[2].p == 0.5, "Pass the share on to nn.Dropout."
    assert net(torch.zeros(3, 784)).shape == (3, 10)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_best_epoch():
    got = ex.best_epoch([0.9, 0.5, 0.4, 0.45, 0.6])
    assert got is not None, "best_epoch() returned nothing."
    assert got == 2
    assert ex.best_epoch([0.3]) == 0
    assert ex.best_epoch([0.5, 0.4, 0.4]) == 1, "With two equal losses, take the first."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_diagnose():
    assert ex.diagnose([2.30, 2.30, 2.29], [2.31, 2.30, 2.30]) == "not learning"
    assert ex.diagnose([1.0, 0.3, 0.05], [1.1, 0.4, 0.6]) == "overfitting"
    assert ex.diagnose([1.0, 0.5, 0.3], [1.1, 0.6, 0.4]) == "keep going"
    assert ex.diagnose([1.0, 0.5, 0.3], [1.1, 0.40, 0.42]) == "keep going", "5% above the best is only a small wobble."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_should_stop():
    assert ex.should_stop([0.9, 0.5, 0.6, 0.7], 2) is True
    assert ex.should_stop([0.9, 0.5, 0.6], 2) is False, "Only one epoch without a new best so far."
    assert ex.should_stop([0.9, 0.5, 0.6, 0.55, 0.4], 2) is False, "The last epoch was the best one."
    assert ex.should_stop([0.9], 1) is False


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_accuracy():
    net = nn.Sequential(nn.Dropout(0.9), nn.Identity())
    X, y = torch.eye(10).repeat(20, 1), torch.arange(10).repeat(20)
    got = ex.accuracy(net, X, y)
    assert got is not None, "accuracy() returned nothing."
    assert isinstance(got, float), "Return a plain number."
    assert got == 1.0, "Dropout is still on. Call model.eval() first."
    assert abs(ex.accuracy(net, X, torch.zeros(200, dtype=torch.int64)) - 0.1) < 1e-6


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_train_with_early_stopping():
    torch.manual_seed(0)
    X, y = digits("train", 0, 1000)
    X_valid, y_valid = digits("train", 1000, 2000)
    loader = DataLoader(TensorDataset(X, y), batch_size=32, shuffle=True)
    net = nn.Sequential(nn.Linear(784, 128), nn.ReLU(), nn.Dropout(0.2), nn.Linear(128, 10))
    losses = ex.train_with_early_stopping(net, loader, X_valid, y_valid, max_epochs=60, patience=3, rate=0.003)
    assert losses is not None, "train_with_early_stopping() returned nothing."
    assert 4 <= len(losses) < 60, f"It ran for {len(losses)} epochs. It should stop by itself long before 60."
    assert len(losses) - 1 - int(np.argmin(losses)) == 3, "It should stop exactly 3 epochs after the best one."
    net.eval()
    with torch.no_grad():
        now = nn.functional.cross_entropy(net(X_valid), y_valid).item()
    assert abs(now - min(losses)) < 1e-4, "The model must hold the weights of the best epoch, not of the last. Did you deepcopy them?"
    X_test, y_test = digits("t10k", 0, 2000)
    share = (net(X_test).argmax(dim=1) == y_test).float().mean().item()
    assert share > 0.8, f"Only {share:.1%} of new pictures were right."
    short = ex.train_with_early_stopping(copy.deepcopy(net), loader, X_valid, y_valid, max_epochs=2, patience=5)
    assert len(short) == 2, "Never train longer than max_epochs."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_save_and_load(tmp_path):
    torch.manual_seed(0)
    net = nn.Sequential(nn.Linear(784, 8), nn.ReLU(), nn.Dropout(0.5), nn.Linear(8, 10))
    path = tmp_path / "digits.pt"
    ex.save_weights(net, path)
    assert path.exists(), "save_weights() did not write a file."
    saved = torch.load(path, weights_only=True)
    assert list(saved) == list(net.state_dict()), "Save model.state_dict(), not the model."
    other = nn.Sequential(nn.Linear(784, 8), nn.ReLU(), nn.Dropout(0.5), nn.Linear(8, 10))
    got = ex.load_weights(other, path)
    assert got is not None, "load_weights() returned nothing. Return the model."
    assert not got.training, "Call model.eval() so that dropout is off."
    X = torch.rand(4, 784)
    net.eval()
    assert torch.equal(got(X), net(X)), "The loaded model should give the same answers as the saved one."
