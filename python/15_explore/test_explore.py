import pytest
import pandas as pd

from helpers import DATA, load

explore = load(__file__, "explore")


def table(name):
    return pd.read_csv(DATA / "luit" / f"{name}.csv")


def test_q1_shape():
    assert explore.shape_of(pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]})) == (3, 2)
    assert explore.shape_of(table("customers")) == (1803, 8)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_missing():
    small = pd.DataFrame({"a": [1, None, 3, 4], "b": ["x", None, None, "y"], "c": [1, 2, 3, 4]})
    got = explore.missing_percent(small)
    assert got.to_dict() == {"b": 50.0, "a": 25.0}, "Leave out columns with nothing missing"
    assert list(got.index) == ["b", "a"], "Highest percent first"
    assert explore.missing_percent(table("applications")).to_dict() == {"decided_on": 12.0}
    assert len(explore.missing_percent(table("branches"))) == 0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_repeats():
    small = pd.DataFrame({"id": [1, 2, 3, 4], "name": ["Asha", "Biju", "Asha", "Asha"], "city": ["A", "B", "A", "C"]})
    assert explore.count_repeats(small, []) == 0
    assert explore.count_repeats(small, ["id"]) == 1
    assert explore.count_repeats(small, ["id", "city"]) == 2
    raw = table("customers_raw")
    assert explore.count_repeats(raw, []) == 0
    assert explore.count_repeats(raw, ["customer_id", "city"]) == 13


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_number_column():
    small = pd.DataFrame({"x": [5, 1, None, 9]})
    assert explore.number_column(small, "x") == {"min": 1, "median": 5, "max": 9, "missing": 1}
    assert explore.number_column(table("customers"), "bureau_score") == {
        "min": 520, "median": 707, "max": 860, "missing": 71}


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_text_column():
    small = pd.DataFrame({"x": ["yes", "no", "yes", None]})
    got = explore.text_column(small, "x")
    assert list(got.columns) == ["count", "percent"]
    assert got.loc["yes", "count"] == 2 and got.loc["yes", "percent"] == 50.0
    assert got["count"].sum() == 4, "Count the missing values too: value_counts(dropna=False)"
    got = explore.text_column(table("applications"), "status")
    assert list(got["count"]) == [1369, 507, 255]
    assert list(got["percent"]) == [64.2, 23.8, 12.0]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_rate_by_group():
    small = pd.DataFrame({"city": ["A", "A", "A", "B", "B", "C"], "ok": [True, False, False, True, False, True]})
    got = explore.rate_by_group(small, "city", "ok", 2)
    assert list(got.columns) == ["rows", "percent"]
    assert list(got.index) == ["B", "A"], "Drop groups smaller than `smallest`, then sort by percent"
    assert list(got["percent"]) == [50.0, 33.3]
    assert list(explore.rate_by_group(small, "city", "ok", 3).index) == ["A"], "A group with exactly `smallest` rows stays"

    applications = table("applications")
    applications["dropped"] = applications["status"] == "dropped"
    got = explore.rate_by_group(applications, "channel", "dropped", 30)
    assert got["rows"].to_dict() == {"app": 655, "partner": 360, "branch": 1116}
    assert got["percent"].to_dict() == {"app": 23.7, "branch": 6.4, "partner": 8.1}
