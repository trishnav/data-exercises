import pandas as pd
import pytest

from helpers import DATA, load

merging = load(__file__, "merging")


def table(name, folder="luit"):
    return pd.read_csv(DATA / folder / f"{name}.csv")


def same(got, want):
    """Compare two tables. The row labels on the left side (the index) do not matter."""
    assert isinstance(got, pd.DataFrame), f"Return a DataFrame. Your function returned {type(got).__name__}."
    assert list(got.columns) == list(want.columns), f"Columns should be {list(want.columns)}, got {list(got.columns)}"
    assert len(got) == len(want), f"Expected {len(want)} rows, got {len(got)}"
    pd.testing.assert_frame_equal(got.reset_index(drop=True), want.reset_index(drop=True), check_dtype=False)


def test_q1_add_branch_name():
    loans = pd.DataFrame({"loan_id": [1, 2, 3], "branch_id": [2, 9, 1]})
    branches = pd.DataFrame({"branch_id": [1, 2], "branch_name": ["Guwahati", "Jorhat"], "state": ["Assam", "Assam"]})
    want = pd.DataFrame({"loan_id": [1, 2, 3], "branch_id": [2, 9, 1], "branch_name": ["Jorhat", None, "Guwahati"]})
    same(merging.add_branch_name(loans, branches), want)
    real = merging.add_branch_name(table("loans"), table("branches"))
    assert (real["branch_name"] == "Guwahati").sum() == 385


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_without_loan():
    customers = pd.DataFrame({"customer_id": [3, 1, 2], "full_name": ["Nitu Bora", "Hiren Roy", "Emon Rai"], "city": ["Jorhat"] * 3})
    loans = pd.DataFrame({"loan_id": [10, 11], "customer_id": [2, 2]})
    want = pd.DataFrame({"customer_id": [1, 3], "full_name": ["Hiren Roy", "Nitu Bora"]})
    same(merging.without_loan(customers, loans), want)
    customers, loans = table("customers"), table("loans")
    assert len(merging.without_loan(customers, loans)) == len(customers) - loans["customer_id"].nunique()


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_add_customer_city():
    loans = pd.DataFrame({"loan_id": [1, 2, 3], "customer_id": [7, 7, 8]})
    customers = pd.DataFrame({"customer_id": [7, 8], "full_name": ["Hiren Roy", "Emon Rai"], "city": ["Jorhat", "Tezpur"]})
    want = pd.DataFrame({"loan_id": [1, 2, 3], "customer_id": [7, 7, 8], "city": ["Jorhat", "Jorhat", "Tezpur"]})
    same(merging.add_customer_city(loans, customers), want)
    twice = pd.DataFrame({"customer_id": [7, 7], "full_name": ["Hiren Roy", "HIREN ROY"], "city": ["Jorhat", "jorhat"]})
    with pytest.raises(pd.errors.MergeError):
        merging.add_customer_city(loans, twice)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_paid_per_loan():
    loans = pd.DataFrame({"loan_id": [1, 2], "product": ["bike", "bike"], "principal": [50000, 60000]})
    emis = pd.DataFrame({"emi_id": [1, 2, 3], "loan_id": [1, 1, 1], "amount_paid": [5000, 5000, 0]})
    want = pd.DataFrame({"loan_id": [1, 2], "principal": [50000, 60000], "total_paid": [10000, 0]})
    same(merging.paid_per_loan(loans, emis), want)
    real = merging.paid_per_loan(table("loans"), table("emis"))
    assert real["principal"].sum() == 86002000, "The principal doubled. Is there one row per loan before you merge?"
    assert real["total_paid"].sum() == 57838795


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_order_money():
    items = pd.DataFrame({
        "order_id": ["a", "a", "b", "c"], "price": [100.0, 50.0, 20.5, 9.0], "freight_value": [10.0, 5.0, 4.5, 1.0]})
    payments = pd.DataFrame({"order_id": ["a", "a", "b", "d"], "payment_value": [100.0, 65.0, 25.0, 70.0]})
    want = pd.DataFrame({"order_id": ["a", "b"], "items_total": [165.0, 25.0], "paid_total": [165.0, 25.0]})
    same(merging.order_money(items, payments), want)
    real = merging.order_money(table("order_items", "olist"), table("payments", "olist"))
    assert len(real) == 98665
    assert round(real["paid_total"].sum(), 2) == 15846280.17


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_match_payments():
    books = pd.DataFrame({"ref": ["P4", "P1", "P2"], "amount": [900, 500, 700]})
    bank = pd.DataFrame({"ref": ["P1", "P2", "P3"], "amount": [500, 70, 300]})
    want = pd.DataFrame({
        "ref": ["P1", "P2", "P3", "P4"],
        "result": ["matched", "amount differs", "missing in books", "missing in bank"],
    })
    same(merging.match_payments(books, bank), want)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_branch_report():
    branches = pd.DataFrame({"branch_id": [1, 2, 3], "branch_name": ["Tezpur", "Jorhat", "Itanagar"]})
    applications = pd.DataFrame({"app_id": [1, 2, 3], "branch_id": [2, 2, 1]})
    loans = pd.DataFrame({"loan_id": [1, 2], "branch_id": [2, 2], "principal": [50000, 60000]})
    want = pd.DataFrame({
        "branch_name": ["Jorhat", "Itanagar", "Tezpur"],
        "applications": [2, 0, 1], "loans": [2, 0, 0], "principal": [110000, 0, 0],
    })
    same(merging.branch_report(branches, applications, loans), want)
    real = merging.branch_report(table("branches"), table("applications"), table("loans"))
    assert real.iloc[0].tolist() == ["Guwahati", 628, 385, 25361000]
    assert real["loans"].sum() == 1330
