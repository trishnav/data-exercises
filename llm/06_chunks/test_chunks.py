import pandas as pd
import pytest
from helpers import DATA, load

ex = load(__file__, "chunks")
HANDBOOK = DATA / "handbook"
PAGE = """# Parking

> A notice that is on every page.

Page LH-99

Read this first.

## Bikes

Park behind the branch.

Lock it.

## Cars

There is no space for cars.
"""


def test_q1_count_words():
    got = ex.count_words("The late fee is 250 rupees.")
    assert got is not None, "count_words() returned nothing. Replace `pass` with your code and return the number."
    assert got == 6
    assert ex.count_words("two\n\n  words ") == 2, "Several spaces or line breaks in a row are still one gap."
    assert ex.count_words("") == 0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_clean_page():
    got = ex.clean_page(PAGE)
    assert got is not None, "clean_page() returned nothing."
    assert "notice" not in got, "Leave out the lines that start with >."
    assert "LH-99" not in got, "Leave out the line with the page number."
    assert got.startswith("# Parking") and got.endswith("cars."), "Remove empty space at both ends, and nothing else."
    assert ex.clean_page("See Page LH-02 for fees") == "See Page LH-02 for fees", "Only a line that STARTS with Page LH- goes."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_split_by_size():
    got = ex.split_by_size("a b c d e f g", 3)
    assert got is not None, "split_by_size() returned nothing."
    assert got == ["a b c", "d e f", "g"]
    assert ex.split_by_size("a b c d e f g", 3, 1) == ["a b c", "c d e", "e f g"], "Each piece starts with the last word of the one before. Stop when a piece reaches the end."
    assert ex.split_by_size("a b", 5, 2) == ["a b"]
    assert ex.split_by_size("", 5) == []
    with pytest.raises(ValueError):
        ex.split_by_size("a b c", 3, 3)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_split_by_heading():
    got = ex.split_by_heading("# Parking\n\nRead this first.\n\n## Bikes\n\nPark behind.\n\nLock it.\n\n## Cars\n\nNo space.")
    assert got is not None, "split_by_heading() returned nothing."
    assert got == [("", "Read this first."), ("Bikes", "Park behind.\n\nLock it."), ("Cars", "No space.")]
    assert ex.split_by_heading("# Title\n\n## Empty\n\n## Full\n\nText") == [("Full", "Text")], "Leave out sections without text."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_make_chunks():
    got = ex.make_chunks("99-parking", PAGE)
    assert got is not None, "make_chunks() returned nothing."
    assert [c["id"] for c in got] == ["99-parking#0", "99-parking#1", "99-parking#2"]
    assert got[0] == {"id": "99-parking#0", "page": "99-parking", "heading": "", "text": "Parking\nRead this first."}
    assert got[2]["text"] == "Parking > Cars\nThere is no space for cars."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_load_chunks():
    got = ex.load_chunks(HANDBOOK)
    assert got is not None, "load_chunks() returned nothing."
    assert len({c["page"] for c in got}) == 14, "There are 14 Markdown pages. questions.csv is not one of them."
    assert len(got) == 85
    assert got[0]["page"] == "01-products" and got[-1]["page"] == "14-staff-conduct", "Go through the files in the order of their names."
    assert len({c["id"] for c in got}) == 85, "Every chunk needs its own id."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_lost_questions():
    questions = pd.DataFrame({
        "question_id": [1, 2, 3, 4],
        "page": ["a", "a", "b", None],
        "evidence": ["three days", "half EMIs", "three days", None],
    })
    chunks = [{"page": "a", "text": "You have three\ndays"}, {"page": "a", "text": "up to half"}, {"page": "b", "text": "EMIs"}]
    got = ex.lost_questions(chunks, questions)
    assert got is not None, "lost_questions() returned nothing. If nothing is lost, return an empty list."
    assert got == [2, 3], "The evidence must be whole, in one chunk, on the right page. A line break counts as a space."
    real = pd.read_csv(HANDBOOK / "questions.csv")
    assert ex.lost_questions(ex.load_chunks(HANDBOOK), real) == [], "Sections keep every answer whole."

    def pieces(overlap):
        texts = {p.stem: ex.clean_page(p.read_text(encoding="utf-8")) for p in HANDBOOK.glob("*.md")}
        return [{"page": page, "text": piece} for page, text in texts.items() for piece in ex.split_by_size(text, 40, overlap)]

    assert len(ex.lost_questions(pieces(0), real)) == 4
    assert len(ex.lost_questions(pieces(10), real)) == 0, "An overlap of 10 words should save the answers that were cut in half."
