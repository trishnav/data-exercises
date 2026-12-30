import matplotlib

matplotlib.use("Agg")  # draw without opening a window

import matplotlib.pyplot as plt
import pandas as pd
import pytest
from matplotlib.axes import Axes
from matplotlib.colors import to_rgb

from helpers import DATA, load

charts = load(__file__, "charts")


@pytest.fixture(autouse=True)
def close_figures():
    yield
    plt.close("all")


def table(name):
    return pd.read_csv(DATA / "luit" / f"{name}.csv")


def drawn(ax):
    assert isinstance(ax, Axes), "The function must end with `return ax`"
    ax.figure.canvas.draw()
    return ax


def names(labels):
    return [label.get_text() for label in labels]


def test_q1_empty_chart():
    ax = drawn(charts.empty_chart())
    assert ax.get_title() == "My first chart"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q2_applications():
    ax = drawn(charts.applications_chart(table("applications")))
    assert ax.get_title() == "Applications by product"
    assert ax.get_xlabel() == "Product"
    assert ax.get_ylabel() == "Applications"
    assert len(ax.patches) == 3, "Draw one bar for each product"
    assert names(ax.get_xticklabels()) == ["bike", "personal", "phone"]
    assert [bar.get_height() for bar in ax.patches] == [1000, 660, 471]
    assert ax.get_ylim()[0] == 0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q3_loans_per_month():
    ax = drawn(charts.loans_per_month_chart(table("loans")))
    assert ax.get_title() == "Loans given out per month"
    assert ax.get_xlabel() == "Month"
    assert ax.get_ylabel() == "Loans"
    assert len(ax.lines) == 1, "Draw one line"
    heights = list(ax.lines[0].get_ydata())
    assert len(heights) == 23, "There are 23 months from January 2025 to November 2026"
    assert sum(heights) == 1330
    assert heights[0] == 43 and heights[-1] == 86, "The months must go from oldest to newest"
    assert ax.get_ylim()[0] == 0, "Start the y-axis at zero with ax.set_ylim(bottom=0)"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q4_income():
    ax = drawn(charts.income_chart(table("customers")))
    assert ax.get_title() == "Median monthly income by occupation"
    assert ax.get_xlabel() == "Rupees per month"
    assert len(ax.patches) == 4, "Draw one bar for each occupation"
    widths = [bar.get_width() for bar in ax.patches]
    assert max(widths) == 25500, "Use ax.barh, and the median of monthly_income"
    assert widths == sorted(widths), "Sort from lowest to highest, so the highest ends up at the top"
    assert names(ax.get_yticklabels())[0] == "student"
    assert len(ax.texts) == 4, "Put the value next to each bar with ax.bar_label"
    assert ax.get_xlim()[0] == 0


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q5_save_chart(tmp_path):
    fig, ax = plt.subplots()
    ax.bar(["bike", "phone"], [3, 5])
    target = tmp_path / "chart.png"
    charts.save_chart(ax, target)
    assert target.exists(), "No image was saved"
    assert target.read_bytes()[1:4] == b"PNG"


@pytest.mark.skip(reason="Delete this line when the test above passes")
def test_q6_late_emis():
    small_emis = pd.DataFrame({
        "loan_id": [1, 1, 2, 2],
        "due_date": ["2026-01-05"] * 4,
        "paid_on": ["2026-01-05", "2026-01-09", "2026-01-03", "2026-01-04"],
    })
    small_loans = pd.DataFrame({"loan_id": [1, 2], "product": ["bike", "phone"]})
    ax = drawn(charts.late_emi_chart(small_emis, small_loans))
    assert [bar.get_height() for bar in ax.patches] == [50, 0], "Paid on the due date or before is not late"

    small_emis["paid_on"] = ["2026-01-05", None, "2026-01-03", "2026-01-04"]
    ax = drawn(charts.late_emi_chart(small_emis, small_loans))
    assert [bar.get_height() for bar in ax.patches] == [50, 0], "An EMI that was never paid is late too"

    ax = drawn(charts.late_emi_chart(table("emis"), table("loans")))
    assert "phone" in ax.get_title().lower(), "Say what the chart shows: the title must name the worst product"
    assert ax.get_xlabel() == "Product"
    assert "%" in ax.get_ylabel(), "Put the unit, %, in the y label"
    assert names(ax.get_xticklabels()) == ["phone", "personal", "bike"]
    assert [bar.get_height() for bar in ax.patches] == pytest.approx([25.3, 15.1, 9.2], abs=0.06)
    assert ax.get_ylim()[0] == 0
    colors = [to_rgb(bar.get_facecolor()) for bar in ax.patches]
    assert colors[0] != colors[1] and colors[1] == colors[2], "Give the first bar its own colour, the others one quiet colour"
