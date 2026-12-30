import pytest
import pandas as pd
from helpers import DATA, load

ex = load(__file__, "ab_tests")

SMALL = pd.DataFrame({
    "group_name": ["reminder"] * 4 + ["no_reminder"] * 5,
    "product": ["bike", "bike", "bike", "phone", "bike", "phone", "phone", "phone", "phone"],
    "paid_on_time": [1, 1, 1, 0, 1, 1, 0, 0, 0],
})


def real():
    return pd.read_csv(DATA / "luit" / "reminder_test.csv")


def test_q1_group_sizes():
    got = ex.group_sizes(SMALL)
    assert got is not None, "group_sizes() returned nothing. Replace `pass` with your code and return the answer."
    assert got == {"reminder": 4, "no_reminder": 5}
    assert ex.group_sizes(real()) == {"reminder": 420, "no_reminder": 420}


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_product_mix():
    got = ex.product_mix(SMALL)
    assert got is not None, "product_mix() returned nothing."
    assert got.loc["bike", "reminder"] == 75 and got.loc["bike", "no_reminder"] == 20, "Each column should add up to 100."
    assert got.loc["phone", "no_reminder"] == 80
    table = ex.product_mix(real())
    assert table.loc["bike", "reminder"] == 40.0 and table.loc["bike", "no_reminder"] == 39.5


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_on_time_rates():
    got = ex.on_time_rates(SMALL)
    assert got is not None, "on_time_rates() returned nothing."
    assert got == {"reminder": 75.0, "no_reminder": 40.0, "difference": 35.0}
    assert ex.on_time_rates(real()) == {"reminder": 85.0, "no_reminder": 80.2, "difference": 4.8}


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_difference_interval():
    new = pd.Series([1] * 60 + [0] * 40)
    old = pd.Series([1] * 50 + [0] * 50)
    got = ex.difference_interval(new, old)
    assert got is not None, "difference_interval() returned nothing."
    low, high = got
    assert abs(low + 0.0372) < 0.001 and abs(high - 0.2372) < 0.001
    test = real()
    low, high = ex.difference_interval(
        test[test["group_name"] == "reminder"]["paid_on_time"],
        test[test["group_name"] == "no_reminder"]["paid_on_time"],
    )
    assert low < 0 < high, "On the real test, 0 is just inside the interval."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_sample_size():
    got = ex.sample_size(0.5, 0.6)
    assert got is not None, "sample_size() returned nothing."
    assert got == 385, "Round up: you cannot ask part of a customer."
    assert ex.sample_size(0.6, 0.5) == 385
    assert ex.sample_size(0.80, 0.85) == 902
    assert ex.sample_size(0.80, 0.81) > 20000


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_peek():
    got = ex.peek(real(), 420)
    assert got is not None, "peek() returned nothing."
    assert got == [0.025, 0.069]
    ten = ex.peek(real(), 84)
    assert len(ten) == 10 and ten[0] == 0.328 and ten[-1] == 0.069
    assert len(ex.peek(real(), 500)) == 1, "Only check after a full step."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_decide():
    assert ex.decide(0.04, 0.09, 0.03) == "launch"
    assert ex.decide(-0.02, 0.01, 0.03) == "stop"
    assert ex.decide(0.01, 0.02, 0.03) == "stop", "An effect can be above 0 and still be too small to pay for."
    assert ex.decide(0.01, 0.09, 0.03) == "not sure yet"
    assert ex.decide(-0.01, 0.09, 0.03) == "not sure yet"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_decide_by_product():
    got = ex.decide_by_product(real(), 0.03)
    assert got is not None, "decide_by_product() returned nothing."
    assert list(got) == ["bike", "personal", "phone"], "List the products in alphabetical order."
    assert set(got.values()) == {"not sure yet"}
    clear = pd.DataFrame({
        "group_name": (["reminder"] * 100 + ["no_reminder"] * 100) * 2,
        "product": ["bike"] * 200 + ["phone"] * 200,
        "paid_on_time": [1] * 90 + [0] * 10 + [1] * 50 + [0] * 50 + [1] * 50 + [0] * 50 + [1] * 90 + [0] * 10,
    })
    assert ex.decide_by_product(clear, 0.03) == {"bike": "launch", "phone": "stop"}
