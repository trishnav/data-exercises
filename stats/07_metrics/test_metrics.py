import pytest
import pandas as pd
from helpers import DATA, check_sql, load, run_sql

FILE = "metrics.sql"


def test_q1_approval_rate():
    check_sql(__file__, FILE, "Q1", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_approval_rate_by_product():
    check_sql(__file__, FILE, "Q2", columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_on_time_rate():
    check_sql(__file__, FILE, "Q3", ordered=True, columns=True)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_overdue():
    check_sql(__file__, FILE, "Q4", columns=True)
    assert run_sql(__file__, FILE, "Q4")[1][0][1] == 67


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_days_past_due():
    check_sql(__file__, FILE, "Q5", ordered=True, columns=True)
    assert sum(row[1] for row in run_sql(__file__, FILE, "Q5")[1]) == 67, "Count each overdue loan once."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_target():
    rows = run_sql(__file__, FILE, "Q6")[1]
    assert len(rows) == 8, f"All 8 branches should be in the answer, even one with no loans. You have {len(rows)}."
    check_sql(__file__, FILE, "Q6", ordered=True, columns=True)


def olist(name):
    return pd.read_csv(DATA / "olist" / f"{name}.csv")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_average_order_value():
    orders = pd.DataFrame({"order_id": ["a", "b", "c"], "order_status": ["delivered", "delivered", "canceled"]})
    payments = pd.DataFrame({"order_id": ["a", "a", "b", "c"], "payment_value": [10.0, 20.0, 50.0, 900.0]})
    got = load(__file__, "shop").average_order_value(orders, payments)
    assert got is not None, "average_order_value() returned nothing. Replace `pass` in shop.py with your code."
    assert got == 40, "Order a has two payments but is one order. Order c was never delivered."
    real = load(__file__, "shop").average_order_value(olist("orders"), olist("payments"))
    assert abs(real - 159.85) < 0.02


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_repeat_rate():
    orders = pd.DataFrame({
        "customer_id": [1, 2, 3, 4, 5],
        "order_id": ["a", "b", "c", "d", "e"],
        "order_status": ["delivered", "delivered", "delivered", "delivered", "canceled"],
    })
    customers = pd.DataFrame({"customer_id": [1, 2, 3, 4, 5], "customer_unique_id": ["x", "x", "y", "z", "y"]})
    got = load(__file__, "shop").repeat_rate(orders, customers)
    assert got is not None, "repeat_rate() returned nothing."
    assert got == 33.3, "Count people with customer_unique_id, and only their delivered orders."
    assert load(__file__, "shop").repeat_rate(olist("orders"), olist("customers")) == 3.0
