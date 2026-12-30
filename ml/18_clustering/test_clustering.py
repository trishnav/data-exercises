import pytest
import numpy as np
import pandas as pd

from helpers import DATA, load

ex = load(__file__, "clustering")
POINTS = [[1, 1], [2, 1], [1, 3], [8, 8], [9, 8], [8, 10]]


def luit():
    return [pd.read_csv(DATA / "luit" / f"{name}.csv") for name in ("customers", "loans", "emis")]


def made_up():
    rng = np.random.default_rng(0)
    centres = [(20000, 50000, 0.0), (60000, 60000, 0.1), (20000, 200000, 0.8)]
    rows = np.vstack([rng.normal(c, (2000, 5000, 0.03), (n, 3)) for c, n in zip(centres, (30, 50, 20))])
    return pd.DataFrame(rows, columns=["monthly_income", "borrowed", "late_share"])


def test_q1_distance():
    got = ex.distance([1, 1], [4, 5])
    assert got is not None, "distance() returned nothing. Replace `pass` with your code and return the answer."
    assert abs(got - 5) < 1e-9
    assert abs(ex.distance([0, 0, 0], [1, 2, 2]) - 3) < 1e-9, "It must work with three numbers too."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_nearest():
    got = ex.nearest(POINTS, [[2, 2], [8, 8]])
    assert got is not None, "nearest() returned nothing."
    assert list(got) == [0, 0, 0, 1, 1, 1]
    assert list(ex.nearest([[0], [10], [6]], [[9], [1], [5]])) == [1, 0, 2]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_move_centres():
    got = ex.move_centres([[0, 0], [2, 4], [10, 10]], [0, 0, 1], 2)
    assert got is not None, "move_centres() returned nothing."
    assert np.allclose(got, [[1, 2], [10, 10]]), "A new centre is the mean of each column over the points of its group."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_k_means():
    got = ex.k_means(POINTS, [[1, 1], [2, 1]])
    assert got is not None, "k_means() returned nothing."
    labels, centres = got
    assert list(labels) == [0, 0, 0, 1, 1, 1], "Keep going until no point changes its group."
    assert np.allclose(centres, [[4 / 3, 5 / 3], [25 / 3, 26 / 3]])


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_customer_table():
    customers = pd.DataFrame({"customer_id": [1, 2, 3], "full_name": ["A", "B", "C"], "monthly_income": [100, 200, 300]})
    loans = pd.DataFrame({"loan_id": [7, 8, 9], "customer_id": [1, 1, 2], "principal": [10, 30, 5]})
    emis = pd.DataFrame({"loan_id": [7, 7, 8, 8, 9], "due_date": ["2026-01-05"] * 5,
                         "paid_on": ["2026-01-05", "2026-01-06", None, "2026-01-01", "2026-01-02"]})
    got = ex.customer_table(customers, loans, emis)
    assert got is not None, "customer_table() returned nothing."
    assert list(got.columns) == ["monthly_income", "borrowed", "late_share"]
    assert list(got.index) == [1, 2], "The index is customer_id. Customers without a loan or an EMI are left out."
    assert got.loc[1].tolist() == [100, 40, 0.5] and got.loc[2].tolist() == [200, 5, 0]
    assert len(ex.customer_table(*luit())) == 1099


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_find_groups():
    table = made_up()
    got = ex.find_groups(table, 3)
    assert got is not None, "find_groups() returned nothing."
    assert sorted(np.bincount(got)) == [20, 30, 50], "Did you scale the table before k-means?"
    real = ex.customer_table(*luit())
    assert len(set(ex.find_groups(real, 4))) == 4
    assert list(ex.find_groups(real, 4)) == list(ex.find_groups(real, 4)), "Fix random_state."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_silhouettes():
    got = ex.silhouettes(made_up(), [2, 3, 4])
    assert got is not None, "silhouettes() returned nothing."
    assert list(got) == [2, 3, 4]
    assert max(got, key=got.get) == 3 and got[3] > 0.7, "Use the scaled table for the score too."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_describe_groups():
    table = pd.DataFrame({"monthly_income": [10, 20, 60, 80], "late_share": [0, 0.5, 0.1, 0.3]})
    got = ex.describe_groups(table, [1, 0, 0, 0])
    assert got is not None, "describe_groups() returned nothing."
    assert list(got.columns) == ["customers", "share", "monthly_income", "late_share"]
    assert got["customers"].tolist() == [3, 1] and got["share"].tolist() == [75, 25]
    assert got["monthly_income"].tolist() == [60, 10], "Use the median, not the mean."
    real = ex.customer_table(*luit())
    groups = ex.describe_groups(real, ex.find_groups(real, 4))
    assert groups["customers"].sum() == 1099
    assert groups["late_share"].max() > 0.4, "One group of real customers pays late about half of the time."
