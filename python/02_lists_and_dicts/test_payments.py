import pytest
import csv

from helpers import DATA, load

PAYMENTS = [
    {"shop": "Zomato", "amount": 327.0, "status": "SUCCESS"},
    {"shop": "Rapido", "amount": 94.0, "status": "SUCCESS"},
    {"shop": "Zomato", "amount": 144.0, "status": "FAILED"},
    {"shop": "KFC", "amount": 309.0, "status": "SUCCESS"},
    {"shop": "Zomato", "amount": 378.0, "status": "SUCCESS"},
]


def statement():
    """The real statement, one dictionary per row that has money going out."""
    rows = []
    with open(DATA / "upi" / "upi_statement.csv", newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            if row["Paid Out"]:
                amount = float(row["Paid Out"].replace("₹", "").replace(",", ""))
                shop = "".join(c for c in row["Description"].upper() if not c.isdigit()).strip()
                rows.append({"shop": shop, "amount": amount, "status": row["Status"]})
    return rows


def test_total():
    payments = load(__file__, "payments")
    assert payments.total([327.0, 94.0, 309.0]) == 730.0
    assert payments.total([]) == 0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_big_payments():
    payments = load(__file__, "payments")
    assert payments.big_payments(PAYMENTS, 300) == ["Zomato", "KFC", "Zomato"]
    assert payments.big_payments(PAYMENTS, 378) == []


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_successful():
    payments = load(__file__, "payments")
    before = [dict(p) for p in PAYMENTS]
    result = payments.successful(PAYMENTS)
    assert [p["amount"] for p in result] == [327.0, 94.0, 309.0, 378.0]
    assert PAYMENTS == before, "The list you were given has changed. Build a new list."
    assert payments.successful([]) == []


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_count_by_status():
    payments = load(__file__, "payments")
    assert payments.count_by_status(PAYMENTS) == {"SUCCESS": 4, "FAILED": 1}
    assert payments.count_by_status([]) == {}


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_total_by_shop():
    payments = load(__file__, "payments")
    assert payments.total_by_shop(PAYMENTS) == {"Zomato": 705.0, "Rapido": 94.0, "KFC": 309.0}
    assert payments.total_by_shop([]) == {}


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_top_shops():
    payments = load(__file__, "payments")
    assert payments.top_shops(PAYMENTS, 2) == [("Zomato", 705.0), ("KFC", 309.0)]
    assert len(payments.top_shops(PAYMENTS, 10)) == 3
    real = statement()
    assert payments.count_by_status(real) == {"SUCCESS": 820, "FAILED": 9}
    assert payments.top_shops(real, 3) == [("HOSTEL RENT PG GUWAHATI", 66000.0), ("BIG BAZAAR", 21622.0), ("IRCTC", 19640.0)]
