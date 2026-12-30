import matplotlib

matplotlib.use("Agg")  # draw without opening a window

import matplotlib.pyplot as plt
import pandas as pd
import pytest
from matplotlib.colors import to_rgb

from helpers import DATA, check_answer, load


@pytest.fixture
def ax():
    loans = pd.read_csv(DATA / "luit" / "loans.csv")
    branches = pd.read_csv(DATA / "luit" / "branches.csv")
    chart = load(__file__, "fix_chart").bike_loan_chart(loans, branches)
    assert chart is not None, "The function must end with `return ax`"
    chart.figure.canvas.draw()
    yield chart
    plt.close("all")


def test_q1_loans_by_branch():
    check_answer(__file__, 1)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_applications_over_time():
    check_answer(__file__, 2)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_incomes():
    check_answer(__file__, 3)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_two_numbers():
    check_answer(__file__, 4)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_one_number():
    check_answer(__file__, 5)


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_axis_starts_at_zero(ax):
    assert ax.get_ylim()[0] == 0, "Bars must start at zero"
    assert ax.get_ylim()[1] >= 79362, "The tallest bar must fit in the chart"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q7_order_and_colour(ax):
    heights = [bar.get_height() for bar in ax.patches]
    assert len(heights) == 8, "Keep all 8 branches"
    assert heights == sorted(heights, reverse=True), "Sort the bars from highest to lowest"
    assert [label.get_text() for label in ax.get_xticklabels()][0] == "Tezpur", "The names must move with their bars"
    assert heights[0] == pytest.approx(79361.7, abs=0.1), "Keep the averages as they were"
    assert len({to_rgb(bar.get_facecolor()) for bar in ax.patches}) == 1, "One colour is enough: the names already tell the bars apart"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q8_words(ax):
    title = ax.get_title()
    assert title and "huge" not in title.lower() and "!" not in title, "Write a calm title that is true"
    assert "bike" in title.lower(), "Say in the title that this is about bike loans"
    assert ax.get_xlabel(), "Name the x-axis"
    assert "rupees" in ax.get_ylabel().lower(), "Put the unit, rupees, in the y label"
