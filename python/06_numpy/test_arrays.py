import pytest
import csv

import numpy as np

from helpers import DATA, load

arrays = load(__file__, "arrays")


def column(table, name):
    """Read one number column of a Luit Finance CSV file into an array. Empty cells become np.nan."""
    with open(DATA / "luit" / f"{table}.csv", newline="", encoding="utf-8") as f:
        return np.array([float(row[name]) if row[name] else np.nan for row in csv.DictReader(f)])


def test_q1_make_array():
    got = arrays.make_array([500, 1200, 800])
    assert isinstance(got, np.ndarray), f"Return a NumPy array. Your function returned {type(got).__name__}."
    assert got.tolist() == [500, 1200, 800]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_add_charge():
    got = arrays.add_charge(np.array([1000, 250, 99]), 2)
    np.testing.assert_allclose(got, [1020, 255, 100.98])
    np.testing.assert_allclose(arrays.add_charge(np.array([1234]), 1.5), [1252.51])


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_count_above():
    assert arrays.count_above(np.array([10, 50, 50, 90]), 50) == 1, "An amount equal to the limit is not above it."
    assert arrays.count_above(np.array([1, 2]), 5) == 0
    assert arrays.count_above(column("loans", "principal"), 100000) == 180


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_average_above():
    assert arrays.average_above(np.array([10, 60, 91]), 50) == 75.5
    assert arrays.average_above(np.array([10, 20]), 50) == 0.0, "Return 0.0 when no amount is above the limit."
    assert arrays.average_above(column("loans", "principal"), 100000) == 116266.67


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_label_sizes():
    got = arrays.label_sizes(np.array([49999, 50000, 120000, 7000]))
    assert list(got) == ["small", "big", "big", "small"]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_average_score():
    assert arrays.average_score(np.array([700, np.nan, 651])) == 675.5
    assert arrays.average_score(column("customers", "bureau_score")) == 706.8


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_branch_totals():
    table = np.array([[1, 2, 3], [10, 20, 30]])
    assert list(arrays.branch_totals(table)) == [6, 60], "One total per row, so two totals here."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_collection_rate():
    assert arrays.collection_rate(np.array([1000, 3000]), np.array([1000, 0])) == 25.0, "Add up first, then divide."
    assert arrays.collection_rate(np.array([0, 0]), np.array([0, 0])) == 0.0
    assert arrays.collection_rate(column("emis", "amount_due"), column("emis", "amount_paid")) == 97.6
