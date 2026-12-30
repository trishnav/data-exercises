from pathlib import Path

from helpers import check_answer


def test_q1_chart_type_months():
    check_answer(__file__, "1")


def test_q2_best_month_2025():
    check_answer(__file__, "2")


def test_q3_chart_type_branches():
    check_answer(__file__, "3")


def test_q4_third_branch():
    check_answer(__file__, "4")


def test_q5_short_axis():
    check_answer(__file__, "5", tolerance=0.06)


def test_q6_chart_file():
    chart = Path(__file__).parent / "chart.png"
    assert chart.exists(), "Save your chart as chart.png in this folder."
    data = chart.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "chart.png is not a PNG picture. Export the chart as PNG instead of renaming a file."
    assert len(data) > 2000, "chart.png looks empty. Export it again."


def test_q7_average_loan_fell():
    check_answer(__file__, "7", tolerance=0.06)
