import pytest
import pandas as pd
from helpers import LUIT, ROOT, load

ex = load(__file__, "drift")


def features():
    return pd.read_csv(LUIT.parent / "emi_features.csv")


def live():
    return pd.read_csv(ROOT / "work" / "02_drift" / "live_scores.csv")


def test_q1_monthly_share():
    small = pd.DataFrame({"due_date": ["2026-01-05", "2026-01-20", "2026-02-05"], "product": ["bike", "phone", "phone"]})
    got = ex.monthly_share(small, "product", "phone")
    assert got is not None, "monthly_share() returned nothing. Replace `pass` with your code and return the Series."
    assert got.to_dict() == {"2026-01": 50.0, "2026-02": 100.0}
    real = ex.monthly_share(features(), "product", "phone")
    assert real["2025-12"] == 0 and real["2026-11"] == 23.7


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_psi():
    got = ex.psi([0.5, 0.5], [0.8, 0.2])
    assert got is not None, "psi() returned nothing."
    assert abs(got - 0.4159) < 0.001
    assert ex.psi([0.3, 0.7], [0.3, 0.7]) == 0
    assert abs(ex.psi([1.0, 0.0], [0.8, 0.2]) - 1.099) < 0.002, "Replace shares below 0.001 by 0.001, or the logarithm breaks."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_psi_categories():
    old, new = pd.Series(["bike", "loan"]), pd.Series(["bike"] * 8 + ["loan"] * 2)
    got = ex.psi_categories(old, new)
    assert got is not None, "psi_categories() returned nothing."
    assert abs(got - 0.4159) < 0.001
    got = ex.psi_categories(pd.Series(["bike"] * 5), pd.Series(["bike"] * 4 + ["phone"]))
    assert got > 1, "A category that exists only in the new data must count too."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_psi_numbers():
    old = pd.Series(range(100), dtype=float)
    got = ex.psi_numbers(old, old)
    assert got is not None, "psi_numbers() returned nothing."
    assert abs(got) < 1e-9
    assert ex.psi_numbers(old, old + 30) > 0.5
    assert ex.psi_numbers(pd.concat([old, pd.Series([None] * 50, dtype=float)]), old) < 0.01, "Leave out missing values."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_drift_report():
    rows = features()
    old, new = rows[rows["due_date"] < "2026-01-01"], rows[rows["due_date"] >= "2026-09-01"]
    got = ex.drift_report(old, new, ["bureau_score", "product", "amount_due"])
    assert got is not None, "drift_report() returned nothing."
    assert list(got.columns) == ["column", "psi", "verdict"]
    assert list(got["column"]) == ["product", "amount_due", "bureau_score"], "The largest PSI comes first."
    assert list(got["verdict"]) == ["changed", "look closer", "stable"]
    assert list(got.index) == [0, 1, 2]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_with_final_labels():
    small = pd.DataFrame({"due_date": ["2026-09-01", "2026-10-11", "2026-10-12", "2026-11-05"]})
    got = ex.with_final_labels(small, "2026-11-10")
    assert got is not None, "with_final_labels() returned nothing."
    assert list(got["due_date"]) == ["2026-09-01", "2026-10-11"], "Exactly 30 days ago is long enough."
    assert len(ex.with_final_labels(live(), "2026-11-10")) == 7782


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_expected_and_real():
    small = pd.DataFrame({"product": ["a", "a", "b"], "chance": [0.1, 0.3, 0.5], "bounced": [1, 0, 0]})
    got = ex.expected_and_real(small, "product")
    assert got is not None, "expected_and_real() returned nothing."
    assert list(got.columns) == ["rows", "expected", "real", "gap"]
    assert got.loc["a"].to_dict() == {"rows": 2, "expected": 20.0, "real": 50.0, "gap": 30.0}
    assert got.loc["b", "gap"] == -50.0, "The gap is real minus expected."
    real = ex.expected_and_real(live(), "product")
    assert real.loc["phone", "gap"] > 7 and abs(real.loc["bike", "gap"]) < 2


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_advice():
    calm = pd.DataFrame({"column": ["x"], "psi": [0.02], "verdict": ["stable"]})
    moved = pd.DataFrame({"column": ["x"], "psi": [0.9], "verdict": ["changed"]})
    good = pd.DataFrame({"rows": [500, 20], "expected": [10.0, 10.0], "real": [11.0, 40.0], "gap": [1.0, 30.0]})
    bad = pd.DataFrame({"rows": [500], "expected": [30.0], "real": [15.0], "gap": [-15.0]})
    got = ex.advice(calm, good, max_gap=5, min_rows=100)
    assert got is not None, "advice() returned nothing."
    assert got == "keep going", "A gap in a group of 20 rows is too small a sample to act on."
    assert ex.advice(moved, good, max_gap=5, min_rows=100) == "watch closely"
    assert ex.advice(calm, bad, max_gap=5, min_rows=100) == "retrain", "Too many expected bounces is a problem as well."
