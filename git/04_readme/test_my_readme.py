import pytest
import re
from pathlib import Path

README = Path(__file__).resolve().parent / "my_readme.md"
SECTIONS = ["The question", "What I found", "The data", "How to run it"]


def text():
    return README.read_text(encoding="utf-8-sig")


def headings():
    """Every ## heading in the file, without the ones inside code blocks."""
    outside_code = re.sub(r"(?ms)^```.*?^```", "", text())
    return re.findall(r"(?m)^##[ \t]+(.+?)[ \t]*$", outside_code)


def section(name):
    """The text between one ## heading and the next."""
    found = re.search(rf"(?ms)^##[ \t]+{re.escape(name)}[ \t]*$(.*?)(?=^##[ \t]|\Z)", text())
    assert found, f"There is no '## {name}' heading in my_readme.md"
    return found.group(1).strip()


def findings():
    return re.findall(r"(?m)^[-*][ \t]+(.+)$", section("What I found"))


def test_q1_title():
    first_line = (text().splitlines() or [""])[0].strip()
    assert first_line == "# Loans by Branch"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_introduction_and_sections():
    before = re.split(r"(?m)^##[ \t]", text())[0]
    introduction = " ".join(before.splitlines()[1:]).strip()
    assert introduction and "TODO" not in introduction, "Write one or two sentences under the title"
    assert headings() == SECTIONS


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_question():
    assert section("The question").endswith("?"), "The question should end with a question mark"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_findings():
    numbers = r"\b(1,?330|385|200|17)\b"
    with_number = [line for line in findings() if re.search(numbers, line)]
    assert len(with_number) >= 2, "Write at least two findings that start with '- ' and contain a number from the project"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_data():
    data = section("The data")
    assert "loans.csv" in data, "Name the file loans.csv"
    assert "branches.csv" in data, "Name the file branches.csv"
    assert re.search(r"invented|made[ -]up|fictional|not real", data, re.I), "Say that the lender is invented"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_how_to_run_it():
    block = re.search(r"(?ms)^```bash[ \t]*$(.*?)^```[ \t]*$", section("How to run it"))
    assert block, "Put the commands between a line with ```bash and a line with ```"
    commands = [line.strip() for line in block.group(1).splitlines() if line.strip()]
    assert commands == ["pip install -r requirements.txt", "python count_loans.py"]


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_ready_for_a_stranger():
    found = section("What I found")
    assert "Itanagar" in found, "Mention Itanagar in What I found"
    assert re.search(r"October|Oct\b|2026", found), "Say when the Itanagar branch opened"
    assert "TODO" not in text(), "There is still a TODO in the file"
