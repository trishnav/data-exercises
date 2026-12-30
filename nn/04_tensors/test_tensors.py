import pytest
import numpy as np
import pandas as pd
import torch
from helpers import DATA, load

ex = load(__file__, "tensors")


def test_q1_to_tensor():
    a = np.array([[1, 2], [3, 4]])
    got = ex.to_tensor(a)
    assert got is not None, "to_tensor() returned nothing. Replace `pass` with your code and return the answer."
    assert isinstance(got, torch.Tensor), f"Return a tensor. You returned {type(got).__name__}."
    assert got.dtype == torch.float32, f"The dtype should be torch.float32. Yours is {got.dtype}."
    assert got.tolist() == [[1, 2], [3, 4]]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_standardise():
    got = ex.standardise(torch.tensor([[1.0, 100.0], [2.0, 300.0], [3.0, 200.0]]))
    assert got is not None, "standardise() returned nothing."
    np.testing.assert_allclose(got.numpy(), [[-1, -1], [0, 1], [1, 0]], atol=1e-6, err_msg="Work on each column, not on the whole table.")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_choose_device(monkeypatch):
    def computer(cuda, mps):
        monkeypatch.setattr(torch.cuda, "is_available", lambda: cuda)
        monkeypatch.setattr(torch.backends.mps, "is_available", lambda: mps)
        return str(ex.choose_device())

    assert computer(False, False) == "cpu"
    assert computer(False, True) == "mps", "A Mac with an Apple chip should give mps."
    assert computer(True, False) == "cuda", "A Colab machine with a GPU should give cuda."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_slope_at():
    got = ex.slope_at(lambda w: (3 * w - 6) ** 2, 4)
    assert got is not None, "slope_at() returned nothing."
    assert isinstance(got, float), "Return a plain number. A tensor with one value has .item()."
    assert abs(got - 36) < 1e-4
    assert abs(ex.slope_at(torch.sigmoid, 0) - 0.25) < 1e-6
    assert abs(ex.slope_at(lambda w: w ** 2, 3) - 6) < 1e-6, "It must work for integers too."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_tiny_gradients():
    got = ex.tiny_gradients(x=2, y=1, w1=0.5, b1=0, w2=3, b2=0)
    assert got is not None, "tiny_gradients() returned nothing."
    assert got == {"w1": 24, "b1": 12, "w2": 4, "b2": 4}, f"You worked these out by hand before. You returned {got}."
    assert ex.tiny_gradients(x=2, y=1, w1=-0.5, b1=0, w2=3, b2=0)["w1"] == 0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_fit_line():
    x = torch.tensor([-1.0, 0.0, 1.0, 2.0])
    got = ex.fit_line(x, 3 * x + 5, steps=500)
    assert got is not None, "fit_line() returned nothing."
    assert abs(got[0] - 3) < 0.01 and abs(got[1] - 5) < 0.01, f"The line is 3x + 5, you found {got}. Do you set the slopes back to zero after each step?"
    one = ex.fit_line(torch.tensor([1.0]), torch.tensor([1.0]), steps=1, rate=0.1)
    np.testing.assert_allclose(one, [0.2, 0.2], atol=1e-6, err_msg="Start at w = 0 and b = 0, and take exactly `steps` steps.")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_price_of_income():
    houses = pd.read_csv(DATA / "houses" / "california_houses.csv")
    got = ex.price_of_income(houses)
    assert got is not None, "price_of_income() returned nothing."
    z = (houses["median_income"] - houses["median_income"].mean()) / houses["median_income"].std()
    want = np.polyfit(z, houses["median_house_value"], 1)[0]
    assert abs(got - want) < 200, f"NumPy's own line says about {want:.0f}, you returned {got}."
