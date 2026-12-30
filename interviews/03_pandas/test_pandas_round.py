import pytest
import pandas as pd

from helpers import DATA, load

SHOP = pd.DataFrame({
    "item": ["pen", "bag", "cap", "tea", "mug", "jam"],
    "kind": ["study", "travel", "travel", "food", "food", "food"],
    "price": [10, 900, 250, 40, 120, 90],
})


def answer(name, *args):
    """Call one of your functions and complain clearly if it returns nothing."""
    result = getattr(load(__file__, "pandas_round"), name)(*args)
    assert result is not None, f"{name} returned None. Write the function and return the result."
    return result


def rows(df):
    return [tuple(row) for row in df.itertuples(index=False)]


def test_q1_second_highest():
    assert answer("second_highest", pd.DataFrame({"score": [70, 90, 90, 40]}), "score") == 70
    assert answer("second_highest", pd.DataFrame({"score": [5.0, None, 8.0]}), "score") == 5
    second_highest = load(__file__, "pandas_round").second_highest
    assert second_highest(pd.DataFrame({"score": [90, 90]}), "score") is None, "Only one different value: return None"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_all_copies():
    people = pd.DataFrame({
        "name": ["Rima", "Dev", "Rima", "Rima", "Dev"],
        "city": ["Tezpur", "Jorhat", "Tezpur", "Silchar", "Jorhat"],
        "visit": [1, 2, 3, 4, 5],
    })
    assert answer("all_copies", people, ["name", "city"])["visit"].tolist() == [1, 2, 3, 5]
    assert answer("all_copies", people, ["name"])["visit"].tolist() == [1, 2, 3, 4, 5]
    assert len(answer("all_copies", people, ["visit"])) == 0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_missing_from():
    members = pd.DataFrame({"member_id": [4, 1, 3, 2], "name": ["Lata", "Rima", "Dev", "Joy"]})
    visits = pd.DataFrame({"member_id": [1, 1, 2], "day": ["Mon", "Tue", "Mon"]})
    got = answer("missing_from", members, visits, "member_id")
    assert list(got.columns) == ["member_id", "name"]
    assert rows(got) == [(4, "Lata"), (3, "Dev")]
    assert len(answer("missing_from", members, visits.head(0), "member_id")) == 4, "If right is empty, every row is missing"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_top_n_per_group():
    before = SHOP.copy()
    got = answer("top_n_per_group", SHOP, "kind", "price", 2)
    assert list(got.columns) == ["item", "kind", "price"]
    assert got["item"].tolist() == ["mug", "jam", "pen", "bag", "cap"]
    assert got.index.tolist() == [0, 1, 2, 3, 4], "Number the index from 0"
    assert answer("top_n_per_group", SHOP, "kind", "price", 1)["item"].tolist() == ["mug", "pen", "bag"]
    pd.testing.assert_frame_equal(SHOP, before)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_month_over_month():
    sales = pd.DataFrame({
        "sold_on": ["2026-02-10", "2025-12-30", "2026-01-05", "2026-01-20", "2026-02-11"],
        "amount": [100, 200, 150, 100, 50],
    })
    before = sales.copy()
    got = answer("month_over_month", sales, "sold_on", "amount")
    assert list(got.columns) == ["month", "total", "change_pct"]
    assert got["month"].tolist() == ["2025-12", "2026-01", "2026-02"]
    assert got["total"].tolist() == [200, 250, 150]
    assert pd.isna(got["change_pct"].iloc[0]), "The first month has nothing to compare with"
    assert got["change_pct"].tolist()[1:] == [25.0, -40.0]
    pd.testing.assert_frame_equal(sales, before)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_product_report():
    small_loans = pd.DataFrame({"loan_id": [1, 2, 3], "product": ["phone", "bike", "phone"], "principal": [100, 900, 200]})
    small_emis = pd.DataFrame({"loan_id": [1, 1, 2, 2, 3, 3], "paid_on": ["2026-01-05", None, "2026-01-05", "2026-02-05", "2026-01-05", "2026-02-05"]})
    got = answer("product_report", small_loans, small_emis)
    assert list(got.columns) == ["product", "loans", "lent", "unpaid_pct"]
    assert rows(got) == [("phone", 2, 300, 25.0), ("bike", 1, 900, 0.0)]

    loans, emis = (pd.read_csv(DATA / "luit" / f"{name}.csv") for name in ["loans", "emis"])
    got = answer("product_report", loans, emis)
    assert got["loans"].sum() == 1330, "There are 1,330 loans. Did a join repeat them?"
    assert got["lent"].sum() == loans["principal"].sum(), "The total lent is wrong. Did a join repeat the loans?"
    assert rows(got) == [("phone", 310, 6004000, 5.0), ("personal", 356, 30085000, 3.8), ("bike", 664, 49913000, 1.6)]
    assert got.index.tolist() == [0, 1, 2], "Number the index from 0"
