import pandas as pd
import pytest
from helpers import ROOT, load

ex = load(__file__, "model_card")
SMALL = pd.DataFrame({
    "product": ["bike", "bike", "bike", "phone", "phone", "gold"],
    "chance": [0.1, 0.2, 0.5, 0.3, 0.1, 0.05],
    "bounced": [0, 0, 1, 1, 1, 0],
})
PARTS = {name: f"Text about {name}." for name in
         ["Purpose", "Not for", "Data", "Results", "Results by group", "Limits", "Owner and date"]}


def scores():
    return pd.read_csv(ROOT / "work" / "01_model_card" / "test_scores.csv")


def test_q1_results():
    got = ex.results(SMALL)
    assert got is not None, "results() returned nothing. Replace `pass` with your code and return the dictionary."
    assert got == {"rows": 6, "bounced": 3, "flagged_pct": 50.0, "precision": 66.7, "recall": 66.7}, "A chance equal to the cutoff is flagged."
    assert ex.results(SMALL[SMALL["product"] == "gold"]) == {"rows": 1, "bounced": 0, "flagged_pct": 0.0, "precision": None, "recall": None}
    real = ex.results(scores())
    assert (real["rows"], real["bounced"], real["precision"], real["recall"]) == (2865, 380, 36.2, 54.7)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_results_by():
    got = ex.results_by(SMALL, "product")
    assert got is not None, "results_by() returned nothing."
    assert list(got.index) == ["bike", "gold", "phone"]
    assert list(got.columns) == ["rows", "bounced", "flagged_pct", "precision", "recall"]
    assert got.loc["bike", "precision"] == 50.0 and got.loc["phone", "recall"] == 50.0
    assert ex.results_by(scores(), "product").loc["bike", "recall"] == 31.1


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_mark_small():
    table = ex.results_by(SMALL, "product")
    got = ex.mark_small(table, min_bounced=2)
    assert got is not None, "mark_small() returned nothing."
    assert [bool(x) for x in got["enough"]] == [False, False, True], "Count the bounces, not the rows."
    assert "enough" not in table.columns, "Work on a copy."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_weakest_group():
    table = pd.DataFrame({"recall": [40.0, None, 10.0, 35.5], "enough": [True, False, False, True]}, index=["a", "b", "c", "d"])
    got = ex.weakest_group(table)
    assert got is not None, "weakest_group() returned nothing."
    assert got == "d", "c is lower, but it is too small to judge."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_to_markdown():
    table = pd.DataFrame({"rows": [3, 2], "recall": [50.0, 31.1], "extra": [1, 1]}, index=["bike", "phone"])
    got = ex.to_markdown(table, ["recall", "rows"])
    assert got is not None, "to_markdown() returned nothing."
    lines = got.split("\n")
    assert lines[:2] == ["| group | recall | rows |", "|---|---|---|"]
    assert [part.strip() for part in lines[2].strip("|").split("|")][:2] == ["bike", "50.0"]
    assert len(lines) == 4 and "31.1" in lines[3]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_write_card():
    got = ex.write_card("Bounce model", dict(reversed(PARTS.items())))
    assert got is not None, "write_card() returned nothing."
    assert got.startswith("# Bounce model\n\n## Purpose\n\nText about Purpose.\n\n## Not for\n\n")
    assert got.index("## Results by group") < got.index("## Limits") < got.index("## Owner and date"), "Use the order of PARTS."
    for bad in ({**PARTS, "Limits": "  "}, {k: v for k, v in PARTS.items() if k != "Limits"}):
        with pytest.raises(ValueError, match="Limits"):
            ex.write_card("Bounce model", bad)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_find_limits():
    got = ex.find_limits(scores(), ["product", "branch_id", "emi_group", "score_known"])
    assert got is not None, "find_limits() returned nothing."
    assert len(got) == 2, f"Expected two sentences, got {got}. Skip groups that are too small to judge."
    assert got[0] == "For product bike, the model finds 31.1% of the bounces. For all rows it is 54.7%."
    assert got[1].startswith("For branch_id 6, the model finds 36.1%")
    assert ex.find_limits(scores(), ["product"], points=50) == []
