import pytest
import numpy as np
import pandas as pd
from helpers import ROOT, load

ex = load(__file__, "embeddings")
HERE = ROOT / "llm" / "02_embeddings"
SMALL = np.array([[1.0, 0.0], [0.0, 2.0], [3.0, 3.0], [-1.0, 0.0]])


def pages():
    return pd.read_csv(HERE / "help_pages.csv"), np.load(HERE / "help_vectors.npy")


def questions():
    return pd.read_csv(HERE / "questions.csv"), np.load(HERE / "question_vectors.npy")


def test_q1_length():
    got = ex.length(np.array([3, 4]))
    assert got is not None, "length() returned nothing. Replace `pass` with your code and return the answer."
    assert abs(got - 5) < 1e-9
    assert abs(ex.length(pages()[1][0]) - 1) < 1e-4, "The vectors of this model all have length 1."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_similarities():
    got = ex.similarities(np.array([2.0, 0.0]), SMALL)
    assert got is not None, "similarities() returned nothing."
    assert np.allclose(got, [1, 0, 0.7071, -1], atol=0.001), f"Got {got}. Divide by both lengths."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_top_k():
    got = ex.top_k(np.array([2.0, 0.0]), SMALL, 2)
    assert got is not None, "top_k() returned nothing."
    assert list(got) == [0, 2], "Return positions, best first."
    assert list(ex.top_k(np.array([2.0, 0.0]), SMALL, 9)) == [0, 2, 1, 3], "If k is larger than the table, return every row."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_search():
    got = ex.search(np.array([2.0, 0.0]), SMALL, ["a", "b", "c", "d"], 3, cutoff=0.5)
    assert got is not None, "search() returned nothing."
    assert got == [("a", 1.0), ("c", 0.71)], "Leave out texts below the cutoff, also when that gives fewer than k."
    (page, vectors), (asked, asked_vectors) = pages(), questions()
    best = ex.search(asked_vectors[0], vectors, list(page["text"]), 1)
    assert "taken twice" in best[0][0], f"For '{asked['text'][0]}' the best page was {best}."
    assert ex.search(asked_vectors[0], vectors, list(page["text"]), 3, cutoff=0.9) == []


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_near_copies():
    got = ex.near_copies(SMALL, 0.7)
    assert got is not None, "near_copies() returned nothing."
    assert [tuple(p) for p in got] == [(0, 2), (1, 2)], "Each pair once, never a row with itself."
    page, vectors = pages()
    pairs = [tuple(p) for p in ex.near_copies(vectors, 0.9)]
    assert pairs == [(11, 38)], "Only one pair of help pages says almost the same."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_guess_topic():
    got = ex.guess_topic(np.array([1.0, 0.1]), SMALL[:3], ["x", "y", "y"])
    assert got is not None, "guess_topic() returned nothing."
    assert got == "x"
    assert ex.guess_topic(np.array([0.2, 1.0]), SMALL[:3], ["x", "y", "y"]) == "y"
    page, vectors = pages()
    right = [ex.guess_topic(v, vectors, list(page["topic"])) == t for v, t in zip(vectors, page["topic"])]
    assert np.mean(right) > 0.8


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_share_found():
    got = ex.share_found(np.array([[1.0, 0.0], [0.0, 1.0]]), [0, 0], SMALL, 1)
    assert got is not None, "share_found() returned nothing."
    assert got == 0.5
    asked, asked_vectors = questions()
    right = asked["right_id"] - 1
    vectors = pages()[1]
    assert abs(ex.share_found(asked_vectors, right, vectors, 1) - 0.4) < 0.01
    assert abs(ex.share_found(asked_vectors, right, vectors, 3) - 0.7) < 0.01
