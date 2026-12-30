import pytest
import pandas as pd

from helpers import DATA, load

cleaning = load(__file__, "cleaning")


def raw():
    return pd.read_csv(DATA / "luit" / "customers_raw.csv")


def same(got, want):
    """Compare two tables. The row labels on the left side (the index) do not matter."""
    assert isinstance(got, pd.DataFrame), f"Return a DataFrame. Your function returned {type(got).__name__}."
    assert list(got.columns) == list(want.columns), f"Columns should be {list(want.columns)}, got {list(got.columns)}"
    assert len(got) == len(want), f"Expected {len(want)} rows, got {len(got)}"
    pd.testing.assert_frame_equal(got.reset_index(drop=True), want.reset_index(drop=True), check_dtype=False)


def values(got):
    assert isinstance(got, pd.Series), f"Return a Series. Your function returned {type(got).__name__}."
    return list(got)


def test_q1_clean_names():
    assert values(cleaning.clean_names(pd.Series([" HIREN ROY", "rekha deka ", "Nitu Bora"]))) == [
        "Hiren Roy", "Rekha Deka", "Nitu Bora"]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_clean_cities():
    assert values(cleaning.clean_cities(pd.Series([" Guwahati", "GUWAHATI", "gauhati ", "Jorhat"]))) == [
        "Guwahati", "Guwahati", "Guwahati", "Jorhat"]
    assert cleaning.clean_cities(raw()["city"]).nunique() == 16


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_to_number():
    got = cleaning.to_number(pd.Series(["₹1,250.00", "343", None, "12,34,567", "see note"]))
    assert pd.api.types.is_numeric_dtype(got), "The result should hold numbers, not text."
    assert got.isna().tolist() == [False, False, True, False, True]
    assert got.dropna().tolist() == [1250, 343, 1234567]
    paid_out = pd.read_csv(DATA / "upi" / "upi_statement.csv")["Paid Out"]
    assert round(cleaning.to_number(paid_out).sum(), 2) == 299077


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_fix_income():
    small = pd.DataFrame({"customer_id": [1, 2, 3], "monthly_income": [99500, 252000, 100000]})
    before = small.copy()
    same(cleaning.fix_income(small), pd.DataFrame({"customer_id": [1, 2, 3], "monthly_income": [99500, 21000, 8333]}))
    same(small, before)
    assert cleaning.fix_income(raw())["monthly_income"].max() == 76500


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_fill_scores():
    small = pd.DataFrame({"customer_id": [1, 2, 3, 4], "bureau_score": [600, None, 700, 720]})
    want = pd.DataFrame({
        "customer_id": [1, 2, 3, 4], "bureau_score": [600, 700, 700, 720],
        "score_missing": [False, True, False, False],
    })
    same(cleaning.fill_scores(small), want)
    assert small["bureau_score"].isna().sum() == 1, "The original table changed. Work on a copy."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_drop_repeats():
    small = pd.DataFrame({
        "customer_id": [90, 7, 8, 9], "full_name": ["Hiren Roy", "Hiren Roy", "Hiren Roy", "Nitu Bora"],
        "city": ["Jorhat", "Jorhat", "Tezpur", "Jorhat"], "monthly_income": [20000, 20000, 20000, 20000],
        "joined_on": ["2025-01-07"] * 4,
    })
    same(cleaning.drop_repeats(small), small.iloc[[1, 2, 3]])


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_clean_customers():
    messy = raw()
    got = cleaning.clean_customers(messy)
    same(got, pd.read_csv(DATA / "luit" / "customers.csv").sort_values("customer_id"))
    same(messy, raw())
