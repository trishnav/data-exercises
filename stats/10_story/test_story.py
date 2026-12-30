import pytest
import re
from pathlib import Path

from helpers import check_answer

MEMO = Path(__file__).resolve().parent / "memo.md"


def read_memo():
    return MEMO.read_text(encoding="utf-8-sig")


def count_words(text):
    """Count what `wc -w` counts, leaving out the # marks of headings."""
    return len([word for word in text.split() if word.strip("#")])


def test_1_title_for_a_line_chart():
    check_answer(__file__, "1")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_2_title_without_a_guess():
    check_answer(__file__, "2")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_3_plain_label():
    check_answer(__file__, "3")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_4_fair_headline():
    check_answer(__file__, "4")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_5_recommendation_to_act_on():
    check_answer(__file__, "5")


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_6_memo_headline():
    lines = read_memo().strip().splitlines() or [""]
    assert re.match(r"#(\s|$)", lines[0]), "The first line of memo.md must start with '# ' and hold your headline."
    headline = lines[0].lstrip("#").strip()
    assert headline, "Your headline is empty. Write it after the '# ' on the first line of memo.md."
    assert re.search(r"\d", headline), "Your headline has no number in digits yet."
    assert count_words(headline) <= 15, f"Your headline has {count_words(headline)} words. Cut it to 15 or fewer."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_7_one_recommendation():
    found = re.findall(r"(?mi)^\W*recommendation:\W*?[ \t]*(.*)$", read_memo())
    assert len(found) == 1, f"Write exactly one line that starts with 'Recommendation:'. Found {len(found)}."
    text = found[0].strip().strip("*").strip()
    assert text, "Your recommendation is empty. Write it after 'Recommendation:' on the same line."
    assert count_words(text) >= 6, "Your recommendation is very short. Say who should do what, and by when."
    assert not re.search(r"[.!?]\s+\S", text), "Your recommendation is more than one sentence. Keep the one that matters most."


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_8_limits_and_length():
    memo = read_memo()
    parts = re.split(r"(?mi)^##\s*what we do not know\s*$", memo)
    assert len(parts) == 2, "Keep the heading '## What we do not know' in memo.md, once."
    after = parts[1].split("\n#")[0]
    assert count_words(after) >= 5, "Write at least one full sentence under '## What we do not know'."
    words = count_words(memo)
    assert 60 <= words <= 150, f"Your memo has {words} words. It should have 60 to 150."
