import pandas as pd
import pytest
from scipy import stats

from helpers import DATA, load

distributions = load(__file__, "distributions")


def table(name):
    return pd.read_csv(DATA / "luit" / f"{name}.csv")


def income():
    return table("customers")["monthly_income"]


def score():
    return table("customers")["bureau_score"].dropna()


def test_q1_share_below():
    assert distributions.share_below(pd.Series([10, 20, 30, 40]), 30) == 0.5, "30 itself is not lower than 30"
    assert distributions.share_below(income(), 20000) == pytest.approx(stats.percentileofscore(income(), 20000, "strict") / 100)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_bins():
    assert distributions.count_in_bins(pd.Series([1, 2, 11, 12, 13]), [0, 10, 20]) == [2, 3]
    got = distributions.count_in_bins(income(), [0, 20000, 40000, 60000, 80000])
    assert got == [482, 1092, 206, 23]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_share_within():
    assert distributions.share_within(pd.Series([1, 2, 3, 4, 5]), 1) == 0.6
    assert distributions.share_within(score(), 1) == pytest.approx(0.691, abs=0.001)
    assert distributions.share_within(score(), 2) == pytest.approx(0.952, abs=0.001)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_z_scores():
    got = distributions.z_scores(pd.Series([1, 2, 3]))
    assert isinstance(got, pd.Series)
    assert list(got) == [-1, 0, 1]
    assert list(distributions.z_scores(score())) == pytest.approx(list(stats.zscore(score(), ddof=1)))


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_fences():
    assert distributions.fences(pd.Series([1, 2, 3, 4, 5])) == (-1, 7)
    assert distributions.fences(income()) == (-1500, 54500)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_outliers():
    small = pd.DataFrame({"name": list("abcdef"), "x": [1, 2, 3, 4, 5, 100]})
    assert list(distributions.outliers(small, "x")["name"]) == ["f"]
    small["x"] = [-100, 2, 3, 4, 5, 6]
    assert list(distributions.outliers(small, "x")["name"]) == ["a"], "Look below the lower fence too"
    got = distributions.outliers(table("customers"), "monthly_income")
    assert len(got) == 44
    assert got["monthly_income"].min() > 54500


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_tail():
    assert distributions.tail(pd.Series([1, 2, 3, 4, 30])) == "right"
    assert distributions.tail(pd.Series([-30, 2, 3, 4, 5])) == "left"
    assert distributions.tail(pd.Series([1, 2, 3, 4, 5])) == "even"
    assert distributions.tail(income()) == "right"
    assert distributions.tail(score()) == "even"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_lateness_bands():
    small = pd.Series([-2, 0, 0, 1, 7, 8, 30, 31])
    assert distributions.lateness_bands(small) == {"1-7": 40.0, "8-30": 40.0, "over 30": 20.0}
    emis = table("emis").dropna(subset=["paid_on"])
    days = (pd.to_datetime(emis["paid_on"]) - pd.to_datetime(emis["due_date"])).dt.days
    got = distributions.lateness_bands(days)
    assert sum(got.values()) == pytest.approx(100, abs=0.2)
    assert got == {"1-7": 43.6, "8-30": 48.2, "over 30": 8.3}
