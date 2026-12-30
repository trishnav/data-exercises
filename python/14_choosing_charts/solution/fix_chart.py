"""This chart misleads. Look at README.md for what to fix."""
import matplotlib.pyplot as plt
import pandas as pd


def bike_loan_chart(loans, branches):
    """Average bike loan at each branch, as bars. Returns the Axes."""
    bikes = loans[loans["product"] == "bike"]
    bikes = bikes.merge(branches[["branch_id", "branch_name"]], on="branch_id")
    average = bikes.groupby("branch_name")["principal"].mean()
    average = average.sort_values(ascending=False)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(average.index, average, color="tab:blue")
    ax.set_ylim(bottom=0)
    ax.set_title("The average bike loan is about the same at every branch")
    ax.set_xlabel("Branch")
    ax.set_ylabel("Average loan (rupees)")
    return ax
