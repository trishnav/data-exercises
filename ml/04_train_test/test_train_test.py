import pytest
import numpy as np
import pandas as pd
from helpers import DATA, load

ex = load(__file__, "train_test")


def houses():
    return pd.read_csv(DATA / "houses" / "california_houses.csv")


def test_q1_split():
    table = pd.DataFrame({"x": range(50)})
    got = ex.split(table)
    assert got is not None, "split() returned nothing. Replace `pass` with your code and return (train, test)."
    train, test = got
    assert (len(train), len(test)) == (40, 10), "Put 20 percent of the rows in test, and return train first."
    assert list(ex.split(table)[1]["x"]) == list(test["x"]), "Use random_state=42, so the split is the same every time."
    assert sorted(test["x"]) != list(range(40, 50)), "The test rows should be random, not the last ones."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_shared_rows():
    table = pd.DataFrame({"x": [5, 5, 5, 5]})
    assert ex.shared_rows(table.iloc[:2], table.iloc[2:]) == 0, "Compare the row labels (the index), not the values."
    assert ex.shared_rows(table.iloc[:3], table.iloc[2:]) == 1
    assert ex.shared_rows(*ex.split(houses())) == 0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_average_error():
    got = ex.average_error(np.array([10, 20, 30]), np.array([13, 18, 30]))
    assert got is not None, "average_error() returned nothing."
    assert abs(got - 5 / 3) < 1e-9, "Take away the minus signs before you take the mean."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_baseline():
    train, test = pd.DataFrame({"price": [10.0, 30.0]}), pd.DataFrame({"price": [100.0, 0.0]})
    got = ex.baseline_error(train, test, "price")
    assert got is not None, "baseline_error() returned nothing."
    assert got == 50, "The guess must be the mean of the training rows, here 20."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_report():
    train = pd.DataFrame({"x": [1.0, 2, 3], "y": [10.0, 20, 30]})
    test = pd.DataFrame({"x": [4.0, 5], "y": [44.0, 50]})
    assert ex.report(train, test, ["x"], "y") == {"train": 0, "test": 2, "baseline": 27}, "Fit on train only."
    real = ex.report(*ex.split(houses()), ["median_income"], "median_house_value")
    assert 60000 < real["train"] < 65000 and 60000 < real["test"] < 66000 and 88000 < real["baseline"] < 94000


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_split_by_date():
    table = pd.DataFrame({"day": ["2026-03-01", "2026-01-05", "2026-02-01", "2026-02-28"]})
    got = ex.split_by_date(table, "day", "2026-02-28")
    assert got is not None, "split_by_date() returned nothing."
    assert list(got[0]["day"]) == ["2026-01-05", "2026-02-01"]
    assert list(got[1]["day"]) == ["2026-03-01", "2026-02-28"], "The first test date itself belongs to test."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_is_it_worth_it():
    train, test = ex.split(houses())
    gain, worth = ex.is_it_worth_it(train, test, ["median_income"], "median_house_value", 10)
    assert 25 < gain < 36 and worth
    applications = pd.read_csv(DATA / "luit" / "applications.csv").merge(
        pd.read_csv(DATA / "luit" / "customers.csv"), on="customer_id")
    past, later = ex.split_by_date(applications, "applied_on", "2026-07-01")
    gain, worth = ex.is_it_worth_it(past, later, ["monthly_income"], "amount_asked", 10)
    assert -5 < gain < 5 and not worth, "Income says almost nothing about the amount asked for."
