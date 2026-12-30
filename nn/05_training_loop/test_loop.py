import pytest
import copy

import numpy as np
import pandas as pd
import torch
from torch import nn
from helpers import DATA, load

ex = load(__file__, "loop")


def houses():
    """House areas in random order: standardised inputs, and prices in units of 100,000 dollars."""
    table = pd.read_csv(DATA / "houses" / "california_houses.csv").dropna().sample(6000, random_state=0)
    X = torch.tensor(table[["longitude", "latitude", "housing_median_age", "median_income"]].to_numpy(), dtype=torch.float32)
    y = torch.tensor(table[["median_house_value"]].to_numpy() / 100_000, dtype=torch.float32)
    X = (X - X[:4000].mean(dim=0)) / X[:4000].std(dim=0)
    return X[:4000], y[:4000], X[4000:], y[4000:]


def line():
    """Points on the line y = 2x + 1."""
    x = torch.linspace(-1, 1, 40).reshape(-1, 1)
    return x, 2 * x + 1


def test_q1_house_net():
    try:
        model = ex.HouseNet(4, 8)
        shapes = sorted(tuple(p.shape) for p in model.parameters())
    except (TypeError, AttributeError) as error:
        raise AssertionError(f"HouseNet(4, 8) did not work yet. Start __init__ with super().__init__() and then make the two layers. Python said: {error}") from None
    assert shapes == [(1,), (1, 8), (8,), (8, 4)], f"Make two nn.Linear layers in __init__. Your weights have the shapes {shapes}."
    got = model(torch.zeros(5, 4))
    assert got is not None, "forward() returned nothing."
    assert got.shape == (5, 1), f"5 rows should give the shape (5, 1), yours is {tuple(got.shape)}."
    X = torch.randn(50, 4)
    bend = model(X) + model(-X) - 2 * model(torch.zeros(50, 4))
    assert bend.abs().max() > 1e-4, "Your network can only draw straight lines. Is relu between the two layers?"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_count_parameters():
    got = ex.count_parameters(nn.Linear(4, 8))
    assert got is not None, "count_parameters() returned nothing."
    assert got == 40, "4 x 8 weights and 8 biases."
    assert ex.count_parameters(nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Linear(8, 1))) == 49


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_make_loader():
    X, y = torch.arange(10.0).reshape(-1, 1), torch.arange(10.0).reshape(-1, 1) * 2
    got = ex.make_loader(X, y, 4, shuffle=False)
    assert got is not None, "make_loader() returned nothing."
    batches = [(a, b) for a, b in got]
    assert [len(a) for a, _ in batches] == [4, 4, 2], "10 rows in batches of 4 give 4, 4 and 2 rows."
    assert batches[0][0].flatten().tolist() == [0, 1, 2, 3]
    torch.manual_seed(0)
    mixed = [(a, b) for a, b in ex.make_loader(X, y, 4, shuffle=True)]
    assert torch.cat([a for a, _ in mixed]).flatten().tolist() != list(range(10)), "shuffle=True must mix the rows."
    assert all(torch.equal(b, a * 2) for a, b in mixed), "Each row must keep its own answer."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_train_one_epoch():
    torch.manual_seed(0)
    X, y = line()
    model = nn.Linear(1, 1)
    before = copy.deepcopy(model.state_dict())
    batches = [(X[:20], y[:20]), (X[20:], y[20:])]
    optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
    first = ex.train_one_epoch(model, batches, nn.MSELoss(), optimizer)
    assert first is not None, "train_one_epoch() returned nothing."
    assert isinstance(first, float), "Return a plain number. loss.item() turns a loss into one."
    assert not torch.equal(before["weight"], model.weight), "The weights did not change. Did you call optimizer.step()?"
    for _ in range(100):
        last = ex.train_one_epoch(model, batches, nn.MSELoss(), optimizer)
    assert last < 0.001, f"After 100 epochs the loss should be close to 0, yours is {last:.3f}. Did you call zero_grad()?"

    frozen = nn.Linear(1, 1)
    want = np.mean([nn.functional.mse_loss(frozen(a), b).item() for a, b in batches])
    got = ex.train_one_epoch(frozen, batches, nn.MSELoss(), torch.optim.SGD(frozen.parameters(), lr=0.0))
    assert abs(got - want) < 1e-5, "Return the mean of the losses of all batches, not only the last one."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_evaluate():
    X, y = line()
    model = nn.Linear(1, 1)
    before = copy.deepcopy(model.state_dict())
    got = ex.evaluate(model, X, y, nn.MSELoss())
    assert got is not None, "evaluate() returned nothing."
    assert isinstance(got, float), "Return a plain number."
    assert abs(got - nn.functional.mse_loss(model(X), y).item()) < 1e-6
    assert torch.equal(before["weight"], model.weight), "evaluate() must not change the weights."
    assert model.weight.grad is None, "evaluate() must not work out slopes."
    assert not model.training, "Call model.eval() first."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_fit():
    torch.manual_seed(0)
    X_train, y_train, X_valid, y_valid = houses()
    history = ex.fit(ex.HouseNet(4, 32), X_train, y_train, X_valid, y_valid, epochs=5)
    assert history is not None, "fit() returned nothing."
    assert set(history) == {"train", "valid"}
    assert len(history["train"]) == 5 and len(history["valid"]) == 5, "One loss per epoch in each list."
    assert history["train"][-1] < history["train"][0], "The training loss should go down."
    average = ((y_valid - y_train.mean()) ** 2).mean().item()
    assert history["valid"][-1] < 0.6 * average, "Your network should beat the average price by a lot."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_typical_miss():
    class Fixed(nn.Module):
        def forward(self, X):
            return X * 0 + 2

    got = ex.typical_miss(Fixed(), torch.zeros(2, 1), torch.tensor([[1.5], [3.0]]))
    assert got is not None, "typical_miss() returned nothing."
    assert abs(got - 75_000) < 1, f"Misses of 50,000 and 100,000 dollars have a mean of 75,000. You returned {got}."

    torch.manual_seed(0)
    X_train, y_train, X_valid, y_valid = houses()
    model = ex.HouseNet(4, 32)
    ex.fit(model, X_train, y_train, X_valid, y_valid, epochs=30)
    A = np.column_stack([X_train.numpy(), np.ones(len(X_train))])
    w = np.linalg.lstsq(A, y_train.numpy(), rcond=None)[0]
    straight = np.abs(np.column_stack([X_valid.numpy(), np.ones(len(X_valid))]) @ w - y_valid.numpy()).mean() * 100_000
    miss = ex.typical_miss(model, X_valid, y_valid)
    assert miss < straight, f"Linear regression misses by {straight:.0f} dollars. Your network misses by {miss:.0f}."
