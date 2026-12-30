"""Look at README.md for the details of each question."""
import pandas as pd


def mean_and_median(values):
    """Q1: Return the mean and the median of a Series, in that order."""
    return values.mean(), values.median()


def effect_of_one_value(values, new):
    """Q2: How far do the mean and the median move when the number `new` is added?"""
    longer = pd.concat([values, pd.Series([new])])
    return longer.mean() - values.mean(), longer.median() - values.median()


def middle_half(values):
    """Q3: Return the 25th percentile, the 75th percentile and the IQR."""
    low = values.quantile(0.25)
    high = values.quantile(0.75)
    return low, high, high - low


def standard_deviation(values):
    """Q4: The standard deviation, step by step, without .std() or .var()."""
    distances = values - values.mean()
    variance = (distances ** 2).sum() / (len(values) - 1)
    return variance ** 0.5


def loan_sizes(loans):
    """Q5: One row per product with loans, mean, median and std of the principal."""
    table = loans.groupby("product")["principal"].agg(["size", "mean", "median", "std"])
    table = table.rename(columns={"size": "loans"})
    return table.round(0)


def average_loan(branch_table):
    """Q6: The average loan of the whole company, from a table with loans and average per branch."""
    total = (branch_table["loans"] * branch_table["average"]).sum()
    return total / branch_table["loans"].sum()


def late_days_summary(emis):
    """Q7: How late do people pay? See README.md for the keys of the dictionary."""
    paid = emis[emis["paid_on"].notna()]
    days = (pd.to_datetime(paid["paid_on"]) - pd.to_datetime(paid["due_date"])).dt.days
    late = days[days > 0]
    return {
        "mean_all": round(days.mean(), 1),
        "percent_late": round((days > 0).mean() * 100, 1),
        "median_when_late": late.median(),
        "mean_when_late": round(late.mean(), 1),
    }
