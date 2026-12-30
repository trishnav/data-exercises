import pytest
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

from helpers import DATA, load

ex = load(__file__, "fairness")

ACTUAL = [0, 0, 0, 0, 1, 1, 0, 0, 1, 1]
FLAGGED = [True, False, False, False, True, False, True, True, True, True]
GROUP = ["a"] * 6 + ["b"] * 4


def cards():
    return pd.read_csv(DATA / "cards" / "card_clients.csv")


def test_q1_age_groups():
    got = ex.age_groups([21, 29, 30, 44, 45, 79])
    assert got is not None, "age_groups() returned nothing. Replace `pass` with your code and return the answer."
    assert list(got) == ["under 30", "under 30", "30 to 44", "30 to 44", "45 and over", "45 and over"]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_rates():
    got = ex.rates(ACTUAL, FLAGGED)
    assert got is not None, "rates() returned nothing."
    assert list(got) == ["stopped", "good_stopped", "bad_caught"]
    assert got["stopped"] == 60, "stopped: of all the clients, how many percent did we stop?"
    assert got["good_stopped"] == 50, "good_stopped: look only at clients who paid (actual is 0)."
    assert got["bad_caught"] == 75, "bad_caught: look only at clients who missed the payment (actual is 1)."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_rates_by_group():
    got = ex.rates_by_group(ACTUAL, FLAGGED, GROUP)
    assert got is not None, "rates_by_group() returned nothing."
    assert list(got.index) == ["a", "b"] and list(got.columns) == ["clients", "stopped", "good_stopped", "bad_caught"]
    assert got.loc["a"].tolist() == [6, 33.3, 25, 50]
    assert got.loc["b"].tolist() == [4, 100, 100, 100]
    clients = cards()
    real = ex.rates_by_group(clients["defaulted"], clients["status_sep"] > 0, clients["sex"])
    assert real["clients"].tolist() == [11888, 18112]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_biggest_gap():
    table = pd.DataFrame({"clients": [500, 300, 12], "good_stopped": [20.0, 26.5, 70.0]}, index=["a", "b", "c"])
    got = ex.biggest_gap(table, "good_stopped")
    assert got is not None, "biggest_gap() returned nothing."
    assert got == 6.5, "Group c has only 12 clients. Leave out groups smaller than `minimum`."
    assert ex.biggest_gap(table, "good_stopped", minimum=10) == 50


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_possible_proxies():
    people = pd.DataFrame({"group": [0, 0, 0, 1, 1, 1], "height": [9, 8, 9, 2, 1, 2],
                           "luck": [3, 1, 2, 2, 3, 1], "pin": [1, 2, 2, 5, 3, 4]})
    got = ex.possible_proxies(people, "group", ["luck", "height", "pin"])
    assert got is not None, "possible_proxies() returned nothing."
    assert list(got) == ["height", "pin"], "A strong minus is as telling as a strong plus. Compare the sizes only."
    assert ex.possible_proxies(cards(), "age", ["status_sep", "marriage", "paid_sep"], strongest=1) == ["marriage"]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_gap_after_training():
    clients = cards()
    train, test = train_test_split(clients, test_size=0.3, random_state=42, stratify=clients["defaulted"])
    behaviour = ["credit_limit", "status_sep", "status_aug", "bill_sep", "paid_sep"]
    with_sex = ex.gap_after_training(train, test, behaviour + ["sex"], 0.25)
    without = ex.gap_after_training(train, test, behaviour, 0.25)
    assert with_sex is not None, "gap_after_training() returned nothing."
    assert with_sex > without, "The gap should shrink when the model can't see the column."
    assert 0 < without < 6, "The gap gets smaller here, but it does not become 0."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_cutoffs_for_same_catch():
    actual = [1, 1, 1, 1, 0, 1, 1, 0]
    risk = [0.9, 0.6, 0.4, 0.2, 0.95, 0.5, 0.3, 0.45]
    group = ["a"] * 5 + ["b"] * 3
    got = ex.cutoffs_for_same_catch(actual, risk, group, 0.5)
    assert got is not None, "cutoffs_for_same_catch() returned nothing."
    assert got == {"a": 0.6, "b": 0.5}, "Look only at the bad cases of the group, from the highest risk down."
    assert ex.cutoffs_for_same_catch(actual, risk, group, 0.6) == {"a": 0.4, "b": 0.3}, "Catch at least the share, so round up."
    assert ex.cutoffs_for_same_catch(actual, risk, group, 1) == {"a": 0.2, "b": 0.3}
