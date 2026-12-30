"""Look at README.md for the details of each question."""
import matplotlib.pyplot as plt
import pandas as pd


def empty_chart():
    """Q1: Return an empty Axes with the title "My first chart"."""
    fig, ax = plt.subplots()
    ax.set_title("My first chart")
    return ax


def applications_chart(applications):
    """Q2: Vertical bars, one per product, showing the number of applications."""
    counts = applications["product"].value_counts()
    fig, ax = plt.subplots()
    ax.bar(counts.index, counts)
    ax.set_title("Applications by product")
    ax.set_xlabel("Product")
    ax.set_ylabel("Applications")
    return ax


def loans_per_month_chart(loans):
    """Q3: One line showing the number of loans given out in each month."""
    months = loans["disbursed_on"].str[:7]
    counts = months.value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(counts.index, counts)
    ax.set_title("Loans given out per month")
    ax.set_xlabel("Month")
    ax.set_ylabel("Loans")
    ax.set_ylim(bottom=0)
    ax.tick_params(axis="x", rotation=90)
    return ax


def income_chart(customers):
    """Q4: Horizontal bars with the median income of each occupation, highest at the top."""
    income = customers.groupby("occupation")["monthly_income"].median().sort_values()
    fig, ax = plt.subplots()
    bars = ax.barh(income.index, income)
    ax.bar_label(bars)
    ax.set_title("Median monthly income by occupation")
    ax.set_xlabel("Rupees per month")
    return ax


def save_chart(ax, path):
    """Q5: Save the figure that `ax` belongs to as an image at `path`."""
    ax.figure.savefig(path, dpi=150, bbox_inches="tight")


def late_emi_chart(emis, loans):
    """Q6: Vertical bars with the percent of EMIs that are late, by product, highest first."""
    both = emis.merge(loans[["loan_id", "product"]], on="loan_id")
    both["late"] = both["paid_on"].isna() | (both["paid_on"] > both["due_date"])
    percent = (both.groupby("product")["late"].mean() * 100).round(1)
    percent = percent.sort_values(ascending=False)
    colors = ["tab:orange"] + ["lightgray"] * (len(percent) - 1)
    fig, ax = plt.subplots()
    bars = ax.bar(percent.index, percent, color=colors)
    ax.bar_label(bars)
    ax.set_title("Phone loans have the most late EMIs")
    ax.set_xlabel("Product")
    ax.set_ylabel("Late EMIs (%)")
    return ax
