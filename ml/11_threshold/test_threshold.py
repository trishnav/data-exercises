import pytest
import numpy as np
import pandas as pd
from helpers import DATA, load
from sklearn.linear_model import LogisticRegression

ex = load(__file__, "threshold")

Y = [1, 0, 1, 0, 0]
CHANCE = [0.9, 0.6, 0.3, 0.2, 0.05]


def test_q1_decide():
    got = ex.decide([0.2, 0.5, 0.8], 0.5)
    assert got is not None, "decide() returned nothing. Replace `pass` with your code and return the answer."
    assert list(got) == [0, 1, 1], "A chance equal to the cutoff counts as 1."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_total_cost():
    got = ex.total_cost([1, 1, 0, 0], [1, 0, 1, 0], 40, 400)
    assert got is not None, "total_cost() returned nothing."
    assert got == 480, "Two calls and one missed bounce: 2 x 40 + 400."
    assert ex.total_cost([1, 0], [0, 0], 40, 400) == 400


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_break_even():
    got = ex.break_even(40, 400)
    assert got is not None, "break_even() returned nothing."
    assert abs(got - 0.1) < 1e-9
    assert abs(ex.break_even(50, 200) - 0.25) < 1e-9


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_best_cutoff():
    got = ex.best_cutoff(Y, CHANCE, [0.1, 0.3, 0.7], 40, 400)
    assert got is not None, "best_cutoff() returned nothing."
    assert got == 0.3, "The costs are 160, 120 and 440."
    assert ex.best_cutoff(Y, CHANCE, [0.7, 0.3, 0.1], 40, 41) == 0.7, "Calls that cost almost as much as a miss need a high cutoff."
    assert ex.best_cutoff(Y, CHANCE, [0.29, 0.28], 40, 400) == 0.28, "Equal costs: return the lower cutoff."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_cutoff_for_recall():
    got = ex.cutoff_for_recall(Y, CHANCE, 0.5)
    assert got is not None, "cutoff_for_recall() returned nothing."
    assert got == 0.9, "Calling only the 0.9 already finds 1 of 2 bounces."
    assert ex.cutoff_for_recall(Y, CHANCE, 0.8) == 0.3


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_calibration_table():
    got = ex.calibration_table([0, 0, 1, 1, 0], [0.05, 0.15, 0.15, 0.9, 0.7], [0, 0.1, 0.5, 1])
    assert got is not None, "calibration_table() returned nothing."
    assert list(got.columns) == ["rows", "predicted", "actual"]
    assert list(got["rows"]) == [1, 2, 2]
    assert np.allclose(got["predicted"], [0.05, 0.15, 0.8]) and np.allclose(got["actual"], [0, 0.5, 0.5])


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_plan():
    emis = pd.read_csv(DATA / "luit" / "emi_features.csv")
    columns = ["past_bounces", "bounced_last", "emi_to_income"]
    train = emis[emis["due_date"] < "2026-05-01"]
    old = emis[(emis["due_date"] >= "2026-05-01") & (emis["due_date"] < "2026-07-01")]
    new = emis[(emis["due_date"] >= "2026-07-01") & (emis["due_date"] < "2026-08-01")]
    model = LogisticRegression(max_iter=1000).fit(train[columns], train["bounced"])
    old_chance, new_chance = model.predict_proba(old[columns])[:, 1], model.predict_proba(new[columns])[:, 1]
    got = ex.plan(old["bounced"], old_chance, new["bounced"], new_chance, 40, 400)
    assert got is not None, "plan() returned nothing."
    assert list(got) == ["cutoff", "call_everyone", "call_nobody", "use_model"]
    assert got["call_everyone"] == 863 * 40 and got["call_nobody"] == 106 * 400
    assert 0.05 <= got["cutoff"] <= 0.20, "Choose the cutoff on the old months."
    assert got["use_model"] < got["call_everyone"], "The model should be cheaper than calling everyone."
    swapped = ex.plan([1, 0], [0.5, 0.3], [1, 0], [0.1, 0.9], 40, 400)
    assert swapped["cutoff"] == 0.31 and swapped["use_model"] == 440, "Never choose the cutoff on the new months."
