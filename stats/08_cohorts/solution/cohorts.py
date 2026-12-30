"""Follow groups of loans over time. Look at README.md for the details of each question."""
import pandas as pd


# Q1
def add_cohort(loans):
    """Return a copy of loans with a new text column cohort, like "2026-03"."""
    return loans.assign(cohort=loans["disbursed_on"].str[:7])


# Q2
def cohort_sizes(loans):
    """Return a Series: cohort -> number of loans."""
    return add_cohort(loans).groupby("cohort")["loan_id"].count()


# Q3
def add_age(emis, loans):
    """Return the EMIs with the cohort of their loan, months_since_start and late (1 or 0)."""
    table = emis.merge(add_cohort(loans)[["loan_id", "disbursed_on", "cohort"]], on="loan_id")
    due, start = pd.to_datetime(table["due_date"]), pd.to_datetime(table["disbursed_on"])
    table["months_since_start"] = (due.dt.year - start.dt.year) * 12 + due.dt.month - start.dt.month
    table["late"] = (table["paid_on"].isna() | (table["paid_on"] > table["due_date"])).astype(int)
    return table


# Q4
def late_table(emis, loans):
    """Return a table: one row per cohort, one column per month since start, the percent late."""
    table = add_age(emis, loans).pivot_table(
        index="cohort", columns="months_since_start", values="late", aggfunc="mean"
    )
    return (table * 100).round(1)


# Q5
def second_loans(loans):
    """Return one row per customer: customer_id, cohort (first loan), days_to_second."""
    ordered = add_cohort(loans).sort_values(["disbursed_on", "loan_id"])
    ordered["number"] = ordered.groupby("customer_id").cumcount() + 1
    first = ordered[ordered["number"] == 1][["customer_id", "cohort", "disbursed_on"]]
    second = ordered[ordered["number"] == 2][["customer_id", "disbursed_on"]]
    people = first.merge(second, on="customer_id", how="left", suffixes=("_first", "_second"))
    gap = pd.to_datetime(people["disbursed_on_second"]) - pd.to_datetime(people["disbursed_on_first"])
    people["days_to_second"] = gap.dt.days
    return people[["customer_id", "cohort", "days_to_second"]]


# Q6
def returned_ever(people):
    """Return a Series: cohort -> percent of customers with a second loan so far."""
    return (people["days_to_second"].notna().groupby(people["cohort"]).mean() * 100).round(1)


# Q7
def returned_within(people, days, last_cohort):
    """Like Q6, but count only returns within `days` and stop at last_cohort."""
    watched = people[people["cohort"] <= last_cohort]
    return ((watched["days_to_second"] <= days).groupby(watched["cohort"]).mean() * 100).round(1)


# Q8
def compare_periods(people, days, early, recent):
    """Return the percent who returned within `days` for two periods, each given as (first, last) cohort."""
    result = {}
    for name, (first, last) in {"early": early, "recent": recent}.items():
        group = people[(people["cohort"] >= first) & (people["cohort"] <= last)]
        result[name] = round((group["days_to_second"] <= days).mean() * 100, 1)
    result["change"] = round(result["recent"] - result["early"], 1)
    return result
