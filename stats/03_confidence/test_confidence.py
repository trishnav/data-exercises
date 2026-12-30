import pandas as pd
import pytest
from scipy import stats

from helpers import DATA, load

confidence = load(__file__, "confidence")


def table(name):
    return pd.read_csv(DATA / "luit" / f"{name}.csv")


def pair(result):
    assert isinstance(result, tuple) and len(result) == 2, "Return two numbers: low, high"
    return result


def test_q1_standard_error():
    small = pd.Series([2, 4, 6, 8])
    assert confidence.standard_error(small) == pytest.approx(stats.sem(small))
    income = table("customers")["monthly_income"]
    assert confidence.standard_error(income) == pytest.approx(stats.sem(income))


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_mean_interval():
    bikes = table("loans").query("product == 'bike'")["principal"]
    low, high = pair(confidence.mean_interval(bikes))
    want = stats.norm.interval(0.95, loc=bikes.mean(), scale=stats.sem(bikes))
    assert (low, high) == pytest.approx(want, abs=1), "Go 1.96 standard errors down and up from the mean"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_share_interval():
    low, high = pair(confidence.share_interval(50, 100))
    assert (low, high) == pytest.approx((0.402, 0.598), abs=0.001)
    low, high = confidence.share_interval(1173, 11495)
    want = stats.norm.interval(0.95, loc=1173 / 11495, scale=(1173 / 11495 * 10322 / 11495 / 11495) ** 0.5)
    assert (low, high) == pytest.approx(want, abs=0.0001)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_sample_means():
    income = table("customers")["monthly_income"]
    means = confidence.many_sample_means(income, 100, 1000, 1)
    assert isinstance(means, list) and len(means) == 1000
    assert len(set(means)) > 100, "Make the generator once, before the loop"
    assert pd.Series(means).mean() == pytest.approx(income.mean(), abs=150)
    assert pd.Series(means).std() == pytest.approx(income.std() / 10, rel=0.1), "Each sample must have `size` values"
    assert means == confidence.many_sample_means(income, 100, 1000, 1), "The same seed must give the same samples"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_hit_rate():
    income = table("customers")["monthly_income"]
    got = confidence.hit_rate(income, 100, 1000, 1)
    assert isinstance(got, float)
    assert 0.925 <= got <= 0.97, "About 95 of 100 intervals should contain the true mean"
    assert confidence.hit_rate(pd.Series([5, 5, 5]), 2, 10, 1) == 1


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_approval_by_branch():
    small = pd.DataFrame({
        "branch_id": [1] * 100 + [2] * 5,
        "status": ["approved"] * 40 + ["rejected"] * 40 + ["dropped"] * 20 + ["approved"] * 4 + ["rejected"],
    })
    got = confidence.approval_by_branch(small)
    assert list(got.columns) == ["decided", "percent", "low", "high"]
    assert list(got.loc[1]) == [80, 50.0, 39.0, 61.0], "Leave out the dropped applications"
    got = confidence.approval_by_branch(table("applications"))
    assert list(got["decided"]) == [554, 241, 235, 142, 198, 208, 277, 21]
    assert list(got.loc[8]) == [21, 81.0, 64.2, 97.7]
