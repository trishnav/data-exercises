import pytest
import pandas as pd

from helpers import DATA, load

dataframes = load(__file__, "dataframes")
LUIT = DATA / "luit"


def same(got, want):
    """Compare two tables. The row labels on the left side (the index) do not matter."""
    assert isinstance(got, pd.DataFrame), f"Return a DataFrame. Your function returned {type(got).__name__}."
    assert list(got.columns) == list(want.columns), f"Columns should be {list(want.columns)}, got {list(got.columns)}"
    assert len(got) == len(want), f"Expected {len(want)} rows, got {len(got)}"
    pd.testing.assert_frame_equal(got.reset_index(drop=True), want.reset_index(drop=True), check_dtype=False)


def test_q1_load_table():
    got = dataframes.load_table(LUIT / "branches.csv")
    assert isinstance(got, pd.DataFrame), f"Return a DataFrame. Your function returned {type(got).__name__}."
    assert list(got["branch_name"])[:2] == ["Guwahati", "Jorhat"]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_table_size():
    assert dataframes.table_size(pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]})) == (3, 2)
    assert dataframes.table_size(pd.read_csv(LUIT / "loans.csv")) == (1330, 10)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_column_average():
    small = pd.DataFrame({"score": [700, None, 651, 650]})
    assert dataframes.column_average(small, "score") == 667.0, "Missing values should be left out of the average."
    assert dataframes.column_average(pd.read_csv(LUIT / "customers.csv"), "monthly_income") == 27347.75


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_count_missing():
    small = pd.DataFrame({"score": [700, None, None], "city": ["Jorhat", "Tezpur", None]})
    assert dataframes.count_missing(small, "score") == 2
    assert dataframes.count_missing(small, "city") == 1
    assert dataframes.count_missing(pd.read_csv(LUIT / "customers.csv"), "bureau_score") == 71


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_add_yearly_income():
    small = pd.DataFrame({"customer_id": [1, 2], "monthly_income": [10000, 25500]})
    want = pd.DataFrame({"customer_id": [1, 2], "monthly_income": [10000, 25500], "yearly_income": [120000, 306000]})
    same(dataframes.add_yearly_income(small), want)
    assert "yearly_income" not in small.columns, "The original table changed. Work on a copy."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_biggest_loans():
    small = pd.DataFrame({
        "loan_id": [4, 2, 3, 1], "customer_id": [9, 9, 8, 7],
        "product": ["bike", "phone", "bike", "personal"], "principal": [70000, 9000, 90000, 70000],
    })
    want = pd.DataFrame({"loan_id": [3, 1, 4], "product": ["bike", "personal", "bike"], "principal": [90000, 70000, 70000]})
    got = dataframes.biggest_loans(small, 3)
    same(got, want)
    assert list(got.index) == [0, 1, 2], "Number the rows again from 0."
    real = dataframes.biggest_loans(pd.read_csv(LUIT / "loans.csv"), 5)
    assert list(real["loan_id"]) == [436, 6, 354, 413, 290]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_channel_share():
    small = pd.DataFrame({"channel": ["app", "branch", "branch"]})
    got = dataframes.channel_share(small)
    assert isinstance(got, pd.Series), f"Return a Series. Your function returned {type(got).__name__}."
    assert got.to_dict() == {"branch": 66.7, "app": 33.3}
    real = dataframes.channel_share(pd.read_csv(LUIT / "applications.csv"))
    assert list(real.items()) == [("branch", 52.4), ("app", 30.7), ("partner", 16.9)]
