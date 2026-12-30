"""This chart misleads. Look at README.md for what to fix."""
import matplotlib.pyplot as plt
import pandas as pd


def bike_loan_chart(loans, branches):
    """Average bike loan at each branch, as bars. Returns the Axes."""
    bikes = loans[loans["product"] == "bike"]
    bikes = bikes.merge(branches[["branch_id", "branch_name"]], on="branch_id")
    average = bikes.groupby("branch_name")["principal"].mean()

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(average.index, average, color=["red", "blue", "green", "orange", "purple", "cyan", "pink", "yellow"])
    ax.set_ylim(72000, 80000)
    ax.set_title("HUGE differences between our branches!!!")
    return ax
