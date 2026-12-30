import pytest
import pandas as pd

from helpers import DATA, load

dates = load(__file__, "dates")


def table(name, folder="luit"):
    return pd.read_csv(DATA / folder / f"{name}.csv")


def same(got, want):
    """Compare two tables. The row labels on the left side (the index) do not matter."""
    assert isinstance(got, pd.DataFrame), f"Return a DataFrame. Your function returned {type(got).__name__}."
    assert list(got.columns) == list(want.columns), f"Columns should be {list(want.columns)}, got {list(got.columns)}"
    assert len(got) == len(want), f"Expected {len(want)} rows, got {len(got)}"
    pd.testing.assert_frame_equal(got.reset_index(drop=True), want.reset_index(drop=True), check_dtype=False)


def days(got):
    """Turn a Series of real dates into text, so that it is easy to compare."""
    assert isinstance(got, pd.Series), f"Return a Series. Your function returned {type(got).__name__}."
    assert pd.api.types.is_datetime64_any_dtype(got), f"The result should hold real dates, but its dtype is {got.dtype}."
    return got.dt.strftime("%Y-%m-%d").tolist()


def test_q1_parse_dates():
    assert days(dates.parse_dates(pd.Series(["05-12-2025", "31-01-2026"]))) == ["2025-12-05", "2026-01-31"]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_parse_mixed():
    got = dates.parse_mixed(pd.Series(["05-12-2025", "06/12/25", "07 Dec 2025", "no date"]))
    assert days(got)[:3] == ["2025-12-05", "2025-12-06", "2025-12-07"]
    assert got.isna().tolist() == [False, False, False, True]
    real = dates.parse_mixed(table("upi_statement", "upi")["Date"])
    assert real.isna().sum() == 0
    assert days(real.sort_values())[0] == "2025-12-01"
    assert days(real.sort_values())[-1] == "2026-11-30"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_weekday_counts():
    got = dates.weekday_counts(pd.Series(pd.to_datetime(["2026-06-01", "2026-06-03", "2026-06-08"])))
    assert isinstance(got, pd.Series), f"Return a Series. Your function returned {type(got).__name__}."
    assert list(got.index) == ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    assert got.tolist() == [2, 0, 1, 0, 0, 0, 0]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_add_days_late():
    small = pd.DataFrame({
        "emi_id": [1, 2, 3, 4], "due_date": ["2026-02-05"] * 4,
        "paid_on": ["2026-02-05", "2026-03-01", "2026-02-02", None],
    })
    before = small.copy()
    want = small.copy()
    want["days_late"] = [0, 24, 0, None]
    same(dates.add_days_late(small), want)
    same(small, before)
    real = dates.add_days_late(table("emis"))["days_late"]
    assert (real > 0).sum() == 1173
    assert real.isna().sum() == 304


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_decision_days():
    small = pd.DataFrame({
        "app_id": [1, 2, 3, 4], "applied_on": ["2026-02-27", "2026-01-10", "2026-01-31", "2026-03-01"],
        "decided_on": ["2026-03-02", "2026-01-12", "2026-02-05", None],
    })
    want = pd.DataFrame({"month": ["2026-01", "2026-02"], "decided": [2, 1], "average_days": [3.5, 3.0]})
    same(dates.decision_days(small), want)
    real = dates.decision_days(table("applications"))
    assert real.iloc[0].tolist() == ["2025-01", 58, 4.2]
    assert real.iloc[-1].tolist() == ["2026-11", 105, 2.2]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_monthly_lending():
    small = pd.DataFrame({
        "loan_id": [1, 2, 3, 4], "disbursed_on": ["2026-04-30", "2026-01-15", "2026-01-31", "2026-02-01"],
        "principal": [7000, 50000, 20000, 60000],
    })
    want = pd.DataFrame({
        "month": ["2026-01", "2026-02", "2026-03", "2026-04"],
        "principal": [70000, 60000, 0, 7000], "change": [None, -10000, -60000, 7000],
    })
    got = dates.monthly_lending(small)
    same(got, want.astype({"change": float}))
    real = dates.monthly_lending(table("loans"))
    assert len(real) == 23
    assert real["principal"].sum() == 86002000


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_late_orders():
    small = pd.DataFrame({
        "order_id": ["a", "b", "c", "d"],
        "order_purchase_timestamp": ["2018-01-30 10:00:00", "2018-01-02 09:00:00", "2018-02-01 08:00:00", "2018-02-03 08:00:00"],
        "order_delivered_customer_date": ["2018-02-10 18:30:00", "2018-01-12 11:00:00", "2018-02-09 12:00:00", None],
        "order_estimated_delivery_date": ["2018-02-10 00:00:00", "2018-01-11 00:00:00", "2018-02-20 00:00:00", "2018-02-20 00:00:00"],
    })
    want = pd.DataFrame({"month": ["2018-01", "2018-02"], "delivered": [2, 1], "late_pct": [50.0, 0.0]})
    same(dates.late_orders(small), want)
    real = dates.late_orders(table("orders", "olist"))
    assert real.loc[real["month"] == "2018-03", "late_pct"].tolist() == [19.0]
    assert real["delivered"].sum() == 96476
