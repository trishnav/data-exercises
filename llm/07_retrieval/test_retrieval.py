import pytest
import numpy as np
import pandas as pd
from helpers import DATA, load

ex = load(__file__, "retrieval")
HANDBOOK = DATA / "handbook"
TEXTS = [
    "Late fees > The late fee\nThe fee is 250 rupees for each late EMI.",
    "Branches > List of branches\nTezpur has the code TEZ-04.",
    "Closing a loan > Closing early\nThe charge is 3% of the amount that is left.",
]


def handbook():
    chunks = pd.read_csv(HANDBOOK / "chunks.csv")
    questions = pd.read_csv(HANDBOOK / "questions.csv")
    return questions, np.load(HANDBOOK / "question_vectors.npy"), chunks, np.load(HANDBOOK / "chunk_vectors.npy")


def test_q1_best_first():
    got = ex.best_first([0.2, 0.9, 0.5], 2)
    assert got is not None, "best_first() returned nothing. Replace `pass` with your code and return the list."
    assert list(got) == [1, 2]
    assert list(ex.best_first([0.2, 0.9], 5)) == [1, 0], "If there are fewer than k, return them all."
    assert list(ex.best_first([0, 0, 1, 0], 3)) == [2, 0, 1], "With equal scores, the one that comes first in the list stays first."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_keyword_scores():
    got = ex.keyword_scores("What does the code TEZ-04 mean?", TEXTS)
    assert got is not None, "keyword_scores() returned nothing."
    assert len(got) == 3, "Return one score for each text."
    assert got[1] > 0.3 and got[0] == 0 and got[2] == 0, "Use stop_words=\"english\", so that words like 'the' don't count."
    assert max(ex.keyword_scores("banana", TEXTS)) == 0, "A question without a known word scores 0 everywhere."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_ranks():
    got = ex.ranks([0.2, 0.9, 0.5])
    assert got is not None, "ranks() returned nothing."
    assert list(got) == [3, 1, 2], "The answer has one rank for each score, in the order of the scores."
    assert list(ex.ranks([5, 4, 3, 9])) == [2, 3, 4, 1]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_fuse():
    got = ex.fuse(np.array([1, 2, 3]), np.array([3, 1, 2]))
    assert got is not None, "fuse() returned nothing."
    assert np.allclose(got, [1 / 61 + 1 / 63, 1 / 62 + 1 / 61, 1 / 63 + 1 / 62])
    assert np.allclose(ex.fuse(np.array([1]), np.array([4]), k=0), [1.25])


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_combined_search():
    vectors = np.array([[1.0, 0.0], [0.0, 1.0], [0.6, 0.8]])
    got = ex.combined_search("TEZ-04", np.array([0.0, 1.0]), TEXTS, vectors, 1)
    assert got is not None, "combined_search() returned nothing."
    assert list(got) == [1], "Both searches put text 1 first."
    questions, question_vectors, chunks, chunk_vectors = handbook()
    found = ex.combined_search(questions["question"][0], question_vectors[0], list(chunks["text"]), chunk_vectors, 3)
    assert len(found) == 3
    assert "01-products" in [chunks["page"][i] for i in found]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_one_per_page():
    pages = ["fees", "fees", "calls", "branches"]
    got = ex.one_per_page([1, 0, 3, 2], pages, 2)
    assert got is not None, "one_per_page() returned nothing."
    assert list(got) == [1, 3], "Position 0 is from the same page as position 1, which was better."
    assert list(ex.one_per_page([0, 1], pages, 3)) == [0]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_count_found():
    got = ex.count_found(*handbook())
    assert got is not None, "count_found() returned nothing."
    assert list(got) == ["words", "meaning", "both"]
    assert max(got.values()) <= 34, "Leave out the 8 questions that the handbook doesn't cover."
    assert 29 <= got["words"] <= 33 and 29 <= got["meaning"] <= 33 and 30 <= got["both"] <= 34, got
    assert got["both"] >= got["words"] and got["both"] >= got["meaning"]
