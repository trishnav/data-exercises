import pytest
import pandas as pd
from helpers import DATA, load

ex = load(__file__, "cohorts")

LOANS = pd.DataFrame({
    "loan_id": [1, 2, 3, 4, 5],
    "customer_id": [10, 11, 10, 12, 10],
    "disbursed_on": ["2025-11-20", "2025-12-31", "2025-12-20", "2025-12-01", "2026-02-01"],
})
EMIS = pd.DataFrame({
    "loan_id": [1, 1, 1, 2, 4],
    "due_date": ["2025-12-05", "2026-01-05", "2026-02-05", "2026-01-05", "2026-01-05"],
    "paid_on": ["2025-12-05", "2026-01-09", None, "2026-01-02", "2026-01-06"],
})
PEOPLE = pd.DataFrame({
    "customer_id": [1, 2, 3, 4, 5, 6],
    "cohort": ["2025-01", "2025-01", "2025-01", "2025-01", "2025-02", "2025-02"],
    "days_to_second": [20.0, 200.0, None, None, 90.0, None],
})


def luit():
    return pd.read_csv(DATA / "luit" / "emis.csv"), pd.read_csv(DATA / "luit" / "loans.csv")


def close(got, want):
    """Every number is within 0.11, so that rounding halves up or down makes no difference."""
    return set(got.index) == set(want) and all(abs(got[k] - v) <= 0.11 for k, v in want.items())


def test_q1_add_cohort():
    got = ex.add_cohort(LOANS)
    assert got is not None, "add_cohort() returned nothing. Replace `pass` with your code and return the table."
    assert list(got["cohort"]) == ["2025-11", "2025-12", "2025-12", "2025-12", "2026-02"]
    assert "cohort" not in LOANS.columns, "Return a copy. Do not change the table you were given."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_cohort_sizes():
    got = ex.cohort_sizes(LOANS)
    assert got is not None, "cohort_sizes() returned nothing."
    assert got.to_dict() == {"2025-11": 1, "2025-12": 3, "2026-02": 1}
    assert ex.cohort_sizes(luit()[1])["2025-01"] == 43


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_add_age():
    got = ex.add_age(EMIS, LOANS)
    assert got is not None, "add_age() returned nothing."
    got = got.sort_values(["loan_id", "due_date"])
    assert list(got["cohort"]) == ["2025-11"] * 3 + ["2025-12"] * 2
    assert list(got["months_since_start"]) == [1, 2, 3, 1, 1], "Remember that the year can change."
    assert list(got["late"]) == [0, 1, 1, 0, 1], "Never paid is late too."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_late_table():
    got = ex.late_table(EMIS, LOANS)
    assert got is not None, "late_table() returned nothing."
    assert got.loc["2025-11", 1] == 0 and got.loc["2025-11", 2] == 100 and got.loc["2025-12", 1] == 50
    assert pd.isna(got.loc["2025-12", 2]), "A month that has not happened yet stays empty. It is not 0."
    real = ex.late_table(*luit())
    assert real.shape == (22, 22)
    assert abs(real.loc["2026-07", 3] - 24.6) <= 0.11 and abs(real.loc["2025-01", 1] - 18.6) <= 0.11


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_second_loans():
    got = ex.second_loans(LOANS)
    assert got is not None, "second_loans() returned nothing."
    assert len(got) == 3, "One row per customer."
    got = got.set_index("customer_id")
    assert got.loc[10, "cohort"] == "2025-11" and got.loc[10, "days_to_second"] == 30, "Use the second loan, not the third."
    assert pd.isna(got.loc[11, "days_to_second"]), "No second loan means an empty value."
    real = ex.second_loans(luit()[1])
    assert len(real) == 1174 and real["days_to_second"].notna().sum() == 130


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_returned_ever():
    got = ex.returned_ever(PEOPLE)
    assert got is not None, "returned_ever() returned nothing."
    assert got.to_dict() == {"2025-01": 50.0, "2025-02": 50.0}


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_returned_within():
    got = ex.returned_within(PEOPLE, 180, "2025-02")
    assert got is not None, "returned_within() returned nothing."
    assert close(got, {"2025-01": 25.0, "2025-02": 50.0}), "Customers who never returned still count in the denominator."
    assert close(ex.returned_within(PEOPLE, 90, "2025-01"), {"2025-01": 25.0}), "Leave out cohorts after last_cohort."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_compare_periods():
    got = ex.compare_periods(PEOPLE, 180, ("2025-01", "2025-01"), ("2025-02", "2025-02"))
    assert got == {"early": 25.0, "recent": 50.0, "change": 25.0}
    people = ex.second_loans(luit()[1])
    real = ex.compare_periods(people, 180, ("2025-01", "2025-05"), ("2026-01", "2026-05"))
    assert real == {"early": 19.4, "recent": 5.3, "change": -14.1}
