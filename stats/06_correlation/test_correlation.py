import pytest
import matplotlib

matplotlib.use("Agg")

import pandas as pd
from helpers import DATA, load

ex = load(__file__, "correlation")

CURVE = pd.DataFrame({"x": [1, 2, 3, 4, 5], "y": [1, 4, 9, 100, 1000]})


def luit():
    return pd.read_csv(DATA / "luit" / "loans.csv"), pd.read_csv(DATA / "luit" / "emis.csv")


def real():
    """Loans with their share of late EMIs, made here so that Q6 and Q7 don't depend on Q5."""
    loans, emis = luit()
    late = (emis["paid_on"].isna() | (emis["paid_on"] > emis["due_date"])).astype(int)
    shares = late.groupby(emis["loan_id"]).mean()
    loans = loans[loans["loan_id"].isin(shares.index)].copy()
    loans["late_share"] = loans["loan_id"].map(shares)
    return loans


def test_q1_pearson():
    got = ex.pearson(CURVE, "x", "y")
    assert got is not None, "pearson() returned nothing. Replace `pass` with your code and return the answer."
    assert got == 0.76
    assert ex.pearson(pd.DataFrame({"a": [1, 2, 3], "b": [6, 4, 2]}), "a", "b") == -1


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_spearman():
    got = ex.spearman(CURVE, "x", "y")
    assert got is not None, "spearman() returned nothing."
    assert got == 1, "y goes up every time x goes up, so Spearman should be 1."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_scatter():
    ax = ex.scatter(CURVE, "x", "y")
    assert ax is not None, "scatter() returned nothing. Return the axes."
    assert len(ax.collections) == 1, "Draw one scatter chart."
    assert [list(p) for p in ax.collections[0].get_offsets()] == CURVE.values.tolist(), "x goes across, y goes up."
    assert (ax.get_xlabel(), ax.get_ylabel(), ax.get_title()) == ("x", "y", "y against x")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_pearson_without_top():
    df = pd.DataFrame({"x": [1, 2, 1, 2, 30], "y": [1, 1, 2, 2, 40]})
    got = ex.pearson_without_top(df, "x", "y", 1)
    assert got is not None, "pearson_without_top() returned nothing."
    assert ex.pearson(df, "x", "y") == 1 and got == 0, "One far away point made the whole correlation."
    assert len(df) == 5, "Do not change the table you were given."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_add_late_share():
    emis = pd.DataFrame({
        "loan_id": [1, 1, 1, 1, 2],
        "due_date": ["2026-01-05", "2026-02-05", "2026-03-05", "2026-04-05", "2026-01-05"],
        "paid_on": ["2026-01-03", "2026-02-05", "2026-03-06", None, "2026-01-05"],
    })
    loans = pd.DataFrame({"loan_id": [1, 2, 3], "principal": [10, 20, 30]})
    got = ex.add_late_share(loans, emis)
    assert got is not None, "add_late_share() returned nothing."
    assert dict(zip(got["loan_id"], got["late_share"])) == {1: 0.5, 2: 0.0}, "Loan 3 has no EMI yet, so leave it out."
    table = ex.add_late_share(*luit())
    assert len(table) == 1244
    assert ex.pearson(table, "principal", "late_share") == -0.17


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_pearson_by_group():
    got = ex.pearson_by_group(real(), "principal", "late_share", "product")
    assert got is not None, "pearson_by_group() returned nothing."
    assert got == {"bike": 0.03, "personal": 0.0, "phone": 0.01}


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_small_and_large():
    got = ex.small_and_large(real())
    assert got is not None, "small_and_large() returned nothing."
    assert got == {"bike": (8.2, 9.4), "personal": (14.6, 13.8), "phone": (21.9, 26.6)}
