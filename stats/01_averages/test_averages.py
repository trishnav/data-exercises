import numpy as np
import pandas as pd
import pytest

from helpers import DATA, load

averages = load(__file__, "averages")


def table(name):
    return pd.read_csv(DATA / "luit" / f"{name}.csv")


def several(result, how_many):
    assert isinstance(result, tuple) and len(result) == how_many, f"Return {how_many} numbers, separated by commas"
    return result


def test_q1_mean_and_median():
    assert several(averages.mean_and_median(pd.Series([10, 20, 60])), 2) == (30, 20)
    income = table("customers")["monthly_income"]
    mean, median = averages.mean_and_median(income)
    assert mean == pytest.approx(np.mean(income))
    assert median == np.median(income)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_one_value():
    mean_move, median_move = several(averages.effect_of_one_value(pd.Series([10, 20, 30]), 100), 2)
    assert mean_move == pytest.approx(20)
    assert median_move == pytest.approx(5)
    income = table("customers")["monthly_income"]
    mean_move, median_move = averages.effect_of_one_value(income, 50_000_000)
    assert mean_move == pytest.approx(27701.0, abs=0.1)
    assert median_move == 0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_middle_half():
    assert several(averages.middle_half(pd.Series([1, 2, 3, 4, 5])), 3) == (2, 4, 2)
    assert averages.middle_half(table("customers")["monthly_income"]) == (19500, 33500, 14000)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_standard_deviation():
    small = pd.Series([2, 4, 4, 4, 5, 5, 7, 9])
    assert averages.standard_deviation(small) == pytest.approx(np.std(small, ddof=1)), "Divide by the count minus 1"
    assert averages.standard_deviation(pd.Series([5, 5, 5])) == 0
    income = table("customers")["monthly_income"]
    assert averages.standard_deviation(income) == pytest.approx(np.std(income, ddof=1))


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_loan_sizes():
    got = averages.loan_sizes(table("loans"))
    assert list(got.columns) == ["loans", "mean", "median", "std"]
    assert list(got.loc["bike"]) == [664, 75170, 74000, 16573]
    assert list(got.loc["personal"]) == [356, 84508, 84000, 33075]
    assert list(got.loc["phone"]) == [310, 19368, 19500, 6463]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_average_loan():
    small = pd.DataFrame({"loans": [9, 1], "average": [100, 200]})
    assert averages.average_loan(small) == pytest.approx(110), "The branch with 9 loans counts 9 times"
    loans = table("loans")
    per_branch = loans.groupby("branch_id")["principal"].agg(["size", "mean"])
    per_branch.columns = ["loans", "average"]
    assert averages.average_loan(per_branch) == pytest.approx(loans["principal"].mean())


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_late_days():
    small = pd.DataFrame({
        "due_date": ["2026-01-05"] * 6,
        "paid_on": ["2026-01-03", "2026-01-05", "2026-01-06", "2026-01-07", "2026-01-20", None],
    })
    assert averages.late_days_summary(small) == {
        "mean_all": 3.2, "percent_late": 60.0, "median_when_late": 2, "mean_when_late": 6.0}
    assert averages.late_days_summary(table("emis")) == {
        "mean_all": 0.5, "percent_late": 10.2, "median_when_late": 9, "mean_when_late": 12.7}
