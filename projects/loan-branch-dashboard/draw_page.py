"""Draw a picture of the finished page from the real numbers.

This is Matplotlib, not Power BI. It shows what the page should say and where things go.
Run it from the data-exercises folder:  python projects/loan-branch-dashboard/draw_page.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).resolve().parent
LUIT = HERE.parents[1] / "data" / "luit"
MONTH, BEFORE = "2026-11", "2026-10"
LAKH = 100_000
BLUE, GREY, INK, SOFT, GRID = "#257de0", "#b9bec6", "#191919", "#666666", "#e6e6e6"

branches = pd.read_csv(LUIT / "branches.csv")
loans = pd.read_csv(LUIT / "loans.csv")
emis = pd.read_csv(LUIT / "emis.csv")
loans["month"] = loans["disbursed_on"].str[:7]

# The numbers
by_month = loans.groupby("month")["principal"].agg(["sum", "count", "mean"])
now, then = by_month.loc[MONTH], by_month.loc[BEFORE]
target = branches["monthly_target_lakh"].sum()

per_branch = branches.set_index("branch_id")[["branch_name", "monthly_target_lakh"]].copy()
in_month = loans[loans["month"] == MONTH]
per_branch["lent"] = in_month.groupby("branch_id")["principal"].sum() / LAKH
per_branch["gap"] = per_branch["lent"] - per_branch["monthly_target_lakh"]
owed = emis.merge(loans[["loan_id", "branch_id"]], on="loan_id", validate="many_to_one")
sums = owed.groupby("branch_id")[["amount_due", "amount_paid"]].sum()
per_branch["unpaid"] = (sums["amount_due"] - sums["amount_paid"]) / LAKH
per_branch["unpaid_share"] = 100 * per_branch["unpaid"] * LAKH / sums["amount_due"]
unpaid = per_branch["unpaid"].sum()
unpaid_share = 100 * unpaid * LAKH / sums["amount_due"].sum()
reached = int((per_branch["gap"] >= 0).sum())

print(by_month.tail(2).round(0))
print(per_branch.round(2).to_string())
print(f"target {target}, reached {reached}, unpaid {unpaid:.2f} lakh, {unpaid_share:.2f}%")

# The page
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK,
                     "axes.edgecolor": GRID, "xtick.color": SOFT, "ytick.color": INK})
fig = plt.figure(figsize=(16, 9), facecolor="white")
change = 100 * (now["sum"] / then["sum"] - 1)
fig.text(0.04, 0.945, f"We lent ₹{now['sum'] / LAKH:.1f} lakh in November, "
         f"₹{target - now['sum'] / LAKH:.1f} lakh short of target", fontsize=23, weight="bold")
fig.text(0.04, 0.905, "Luit Finance, all branches, November 2026", fontsize=12, color=SOFT)

cards = [
    ("Lent in November", f"₹{now['sum'] / LAKH:.1f} lakh",
     f"{100 * now['sum'] / LAKH / target:.0f}% of the ₹{target} lakh target. October: ₹{then['sum'] / LAKH:.1f} lakh"),
    ("Loans given", f"{now['count']:.0f}", f"October: {then['count']:.0f}"),
    ("Average loan", f"₹{now['mean']:,.0f}", f"October: ₹{then['mean']:,.0f}"),
    ("Unpaid EMIs, all months", f"₹{unpaid:.1f} lakh", f"{unpaid_share:.1f}% of all EMIs due so far"),
]
for x, (label, value, note) in zip([0.04, 0.38, 0.54, 0.73], cards):
    big = 38 if x == 0.04 else 26
    fig.text(x, 0.845, label, fontsize=12, color=SOFT)
    fig.text(x, 0.775, value, fontsize=big, weight="bold")
    fig.text(x, 0.74, note, fontsize=11, color=SOFT)


def clean(ax, title, left):
    fig.text(left, ax.get_position().y1 + 0.018, title, fontsize=13.5, weight="bold")
    ax.spines[["top", "right", "left", "bottom"]].set_visible(False)
    ax.tick_params(length=0)


ax = fig.add_axes([0.09, 0.385, 0.87, 0.25])
values = by_month["sum"] / LAKH
clean(ax, f"Same number of loans as October, but smaller ones, so lending fell {abs(change):.0f}%", 0.04)
ax.plot(range(len(values)), values, color=BLUE, linewidth=2)
ax.scatter(len(values) - 1, values.iloc[-1], color=BLUE, s=64, zorder=3)
ax.annotate(f"₹{values.iloc[-1]:.1f} lakh", (len(values) - 1, values.iloc[-1]),
            xytext=(0, -20), textcoords="offset points", ha="center", weight="bold")
ax.set_ylim(0, 52)
ax.set_xlim(-0.4, len(values) - 0.3)
ax.set_yticks([0, 20, 40], ["0", "₹20 lakh", "₹40 lakh"], color=SOFT)
ax.grid(axis="y", color=GRID, linewidth=1)
ax.set_axisbelow(True)
names = pd.to_datetime(values.index + "-01").strftime("%b\n%Y")
ax.set_xticks(range(0, len(values), 2), names[::2])

ax = fig.add_axes([0.09, 0.075, 0.4, 0.2])
rows = per_branch.sort_values("gap")[::-1]
clean(ax, f"{reached} of {len(rows)} branches reached target. Silchar fell short by the most", 0.04)
ax.barh(rows["branch_name"], rows["lent"], height=0.62, color=[BLUE if g >= 0 else GREY for g in rows["gap"]])
for y, (_, r) in enumerate(rows.iterrows()):
    ax.plot([r["monthly_target_lakh"]] * 2, [y - 0.42, y + 0.42], color=INK, linewidth=2)
    size = f"{abs(r['gap']):.1f}" if abs(r["gap"]) >= 0.05 else "just"
    word = "over" if r["gap"] >= 0 else "short"
    ax.text(max(r["lent"], r["monthly_target_lakh"]) + 0.2, y,
            f"₹{r['lent']:.1f} lakh, {size} {word}", va="center", fontsize=10.5)
ax.set_xlim(0, 15.5)
ax.set_xticks([])
fig.text(0.04, 0.045, "Blue: reached target.  Grey: did not.  Black line: target for the month.", fontsize=10, color=SOFT)

ax = fig.add_axes([0.59, 0.075, 0.37, 0.2])
rows = per_branch.sort_values("unpaid")
clean(ax, "Most unpaid EMI money: Siliguri. Highest share: Tezpur", 0.54)
ax.barh(rows["branch_name"], rows["unpaid"], height=0.62, color=BLUE)
for y, (_, r) in enumerate(rows.iterrows()):
    ax.text(r["unpaid"] + 0.05, y, f"₹{r['unpaid']:.1f} lakh, {r['unpaid_share']:.1f}%", va="center", fontsize=10.5)
ax.set_xlim(0, 4.6)
ax.set_xticks([])
fig.text(0.54, 0.045, "Share: unpaid rupees as a part of all EMIs due so far.", fontsize=10, color=SOFT)

fig.text(0.96, 0.012, "Drawn in Python (Matplotlib) from the course data. Not a Power BI screenshot.",
         fontsize=9.5, color=SOFT, ha="right")
fig.savefig(HERE / "dashboard_drawn_in_python.png", dpi=110)
