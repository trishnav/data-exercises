import pytest
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from helpers import DATA, load

ex = load(__file__, "evaluate")
HANDBOOK = DATA / "handbook"


def results(*ranks):
    return [{"question_id": i, "kind": "same words", "rank": rank} for i, rank in enumerate(ranks, 1)]


def handbook_searches():
    """Two real searches over the handbook: one by words, one by meaning."""
    questions = pd.read_csv(HANDBOOK / "questions.csv")
    chunks = pd.read_csv(HANDBOOK / "chunks.csv").to_dict("records")
    vectorizer = TfidfVectorizer(stop_words="english")
    rows = vectorizer.fit_transform([c["text"] for c in chunks])
    question_vectors = dict(zip(questions["question"], np.load(HANDBOOK / "question_vectors.npy")))
    chunk_vectors = np.load(HANDBOOK / "chunk_vectors.npy")

    def in_order(scores):
        return [chunks[i] for i in np.argsort(-scores, kind="stable")]

    def by_words(question):
        return in_order((rows @ vectorizer.transform([question]).T).toarray().ravel())

    def by_meaning(question):
        return in_order(chunk_vectors @ question_vectors[question])

    return questions, by_words, by_meaning


def test_q1_recall_at():
    got = ex.recall_at([1, 4, 2, None], 3)
    assert got is not None, "recall_at() returned nothing. Replace `pass` with your code and return the share."
    assert got == 0.5
    assert ex.recall_at([1, 4, 2, None], 4) == 0.75, "A rank of exactly k counts."
    assert ex.recall_at([None, None], 5) == 0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_mean_reciprocal_rank():
    got = ex.mean_reciprocal_rank([1, 4, 2, None])
    assert got is not None, "mean_reciprocal_rank() returned nothing."
    assert abs(got - 0.4375) < 1e-9, "(1 + 0.25 + 0.5 + 0) / 4. A question without a right chunk still counts, with 0."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_is_right():
    chunk = {"page": "06-late-fees", "text": "The late fee\nThe fee is 250\nrupees."}
    got = ex.is_right(chunk, "06-late-fees", "250 rupees")
    assert got is not None, "is_right() returned nothing."
    assert got, "A line break counts as a space. Use one_line on both texts."
    assert not ex.is_right(chunk, "02-rates-and-fees", "250 rupees"), "The same words on another page don't count."
    assert not ex.is_right(chunk, "06-late-fees", "350 rupees"), "The right page without the answer doesn't count."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_first_right():
    found = [{"page": "b", "text": "half EMIs"}, {"page": "a", "text": "a call"}, {"page": "a", "text": "half EMIs"}, {"page": "a", "text": "half EMIs"}]
    got = ex.first_right(found, "a", "half EMIs")
    assert got is not None, "first_right() returned nothing."
    assert got == 3, "Count from 1, and stop at the first right chunk."
    assert ex.first_right(found, "c", "half EMIs") is None
    assert ex.first_right([], "a", "half EMIs") is None


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_rank_questions():
    questions, by_words, by_meaning = handbook_searches()
    got = ex.rank_questions(by_words, questions)
    assert got is not None, "rank_questions() returned nothing."
    assert len(got) == 34, "Leave out the 8 questions without a page. They have no right rank."
    assert set(got[0]) == {"question_id", "kind", "rank"}
    words = sum(r["rank"] is not None and r["rank"] <= 3 for r in got)
    meaning = sum(r["rank"] is not None and r["rank"] <= 3 for r in ex.rank_questions(by_meaning, questions))
    assert 25 <= words <= 29 and 28 <= meaning <= 32, (words, meaning)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_recall_by_kind():
    data = [{"question_id": i, "kind": kind, "rank": rank} for i, (kind, rank) in enumerate([("other words", 1), ("other words", None), ("other words", 7), ("code or number", 2)])]
    got = ex.recall_by_kind(data, 3)
    assert got is not None, "recall_by_kind() returned nothing."
    assert got == {"code or number": 1.0, "other words": 0.33}


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_compare():
    got = ex.compare(results(1, 5, None, 2), results(3, 2, 1, 4), 3)
    assert got is not None, "compare() returned nothing."
    assert got == {"fixed": [2, 3], "broken": [4]}, "Question 1 moved from 1 to 3, which is still within the first 3."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_decide():
    got = ex.decide(results(5, 5, 1), results(1, 1, 1), 3)
    assert got is not None, "decide() returned nothing."
    assert got == "keep the change"
    assert ex.decide(results(1, 1, 1), results(1, 9, None), 3) == "go back"
    assert ex.decide(results(5, 5, 1), results(1, 1, 9), 3) == "no clear difference", "Two fixed and one broken is a gain of only 1."
    assert ex.decide(results(5, 5, 1), results(1, 1, 9), 3, smallest=1) == "keep the change"
    questions, by_words, by_meaning = handbook_searches()
    before, after = ex.rank_questions(by_words, questions), ex.rank_questions(by_meaning, questions)
    assert ex.decide(before, before, 3) == "no clear difference"
    assert ex.decide(before, after, 3) == "keep the change", ex.compare(before, after, 3)
