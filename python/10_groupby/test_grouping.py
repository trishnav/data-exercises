import pytest
import pandas as pd

from helpers import DATA, load

grouping = load(__file__, "grouping")

LOANS = pd.DataFrame({
    "loan_id": [1, 2, 3, 4, 5], "branch_id": [2, 1, 1, 2, 1],
    "product": ["phone", "bike", "bike", "bike", "personal"], "principal": [10000, 50000, 75001, 30000, 25000],
})


def table(name):
    return pd.read_csv(DATA / "luit" / f"{name}.csv")


def same(got, want):
    """Compare two tables. The row labels on the left side (the index) do not matter."""
    assert isinstance(got, pd.DataFrame), f"Return a DataFrame. Your function returned {type(got).__name__}."
    assert list(got.columns) == list(want.columns), f"Columns should be {list(want.columns)}, got {list(got.columns)}"
    assert len(got) == len(want), f"Expected {len(want)} rows, got {len(got)}"
    pd.testing.assert_frame_equal(got.reset_index(drop=True), want.reset_index(drop=True), check_dtype=False)


def test_q1_loans_per_product():
    want = pd.DataFrame({"product": ["bike", "personal", "phone"], "loans": [3, 1, 1]})
    same(grouping.loans_per_product(LOANS), want)
    assert list(grouping.loans_per_product(table("loans"))["loans"]) == [664, 356, 310]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_product_summary():
    want = pd.DataFrame({
        "product": ["bike", "personal", "phone"], "loans": [3, 1, 1],
        "total_principal": [155001, 25000, 10000], "average_principal": [51667.0, 25000.0, 10000.0],
    })
    same(grouping.product_summary(LOANS), want)
    assert list(grouping.product_summary(table("loans"))["average_principal"]) == [75170.18, 84508.43, 19367.74]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_big_cities():
    small = pd.DataFrame({"city": ["Tezpur", "Silchar", "Jorhat", "Silchar", "Jorhat", "Jorhat", "Agartala", "Agartala"]})
    want = pd.DataFrame({"city": ["Jorhat", "Agartala", "Silchar"], "customers": [3, 2, 2]})
    same(grouping.big_cities(small, 2), want)
    real = grouping.big_cities(table("customers"), 150)
    assert list(real["city"]) == ["Guwahati", "Siliguri", "Jorhat", "Silchar", "Shillong"]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_scores_by_occupation():
    small = pd.DataFrame({
        "customer_id": [1, 2, 3, 4], "occupation": ["student", "farmer", "student", "student"],
        "bureau_score": [700, 640, None, 651],
    })
    want = pd.DataFrame({
        "occupation": ["farmer", "student"], "customers": [1, 3], "with_score": [1, 2], "average_score": [640.0, 675.5],
    })
    same(grouping.scores_by_occupation(small), want)
    assert list(grouping.scores_by_occupation(table("customers"))["with_score"]) == [213, 840, 562, 117]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_approval_rates():
    small = pd.DataFrame({
        "app_id": [1, 2, 3, 4, 5, 6], "channel": ["partner", "branch", "app", "app", "app", "branch"],
        "status": ["dropped", "approved", "approved", "rejected", "dropped", "approved"],
    })
    want = pd.DataFrame({
        "channel": ["branch", "app", "partner"], "applications": [2, 3, 1],
        "approved": [2, 1, 0], "approval_rate": [100.0, 33.3, 0.0],
    })
    before = small.copy()
    same(grouping.approval_rates(small), want)
    same(small, before)
    assert list(grouping.approval_rates(table("applications"))["approval_rate"]) == [67.8, 67.2, 56.5]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_add_branch_share():
    before = LOANS.copy()
    want = LOANS.copy()
    want["branch_share"] = [25.0, 33.33, 50.0, 75.0, 16.67]
    same(grouping.add_branch_share(LOANS), want)
    same(LOANS, before)
    real = grouping.add_branch_share(table("loans"))
    assert abs(real["branch_share"].sum() - 800) < 1, "Each of the 8 branches should add up to about 100."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_branch_by_product():
    got = grouping.branch_by_product(LOANS)
    assert isinstance(got, pd.DataFrame), f"Return a DataFrame. Your function returned {type(got).__name__}."
    assert list(got.columns) == ["bike", "personal", "phone"]
    assert got.loc[1].to_dict() == {"bike": 125001, "personal": 25000, "phone": 0}
    assert got.loc[2].to_dict() == {"bike": 30000, "personal": 0, "phone": 10000}
    assert grouping.branch_by_product(table("loans")).loc[8, "personal"] == 514000


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_weak_months():
    small = pd.DataFrame({
        "due_date": ["2026-02-05", "2026-01-05", "2026-01-05", "2026-03-05"],
        "amount_due": [2000, 1000, 1000, 1000], "amount_paid": [1500, 1000, 1000, 950],
    })
    want = pd.DataFrame({"due_date": ["2026-02-05"], "due": [2000], "collected": [1500], "collection_rate": [75.0]})
    same(grouping.weak_months(small, 95), want)
    real = grouping.weak_months(table("emis"), 97)
    assert list(real["due_date"]) == ["2026-08-05", "2026-09-05", "2026-10-05", "2026-11-05"]
