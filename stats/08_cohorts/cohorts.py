"""Follow groups of loans over time. Look at README.md for the details of each question."""
import pandas as pd


# Q1
def add_cohort(loans):
    """Return a copy of loans with a new text column cohort, like "2026-03"."""
    pass


# Q2
def cohort_sizes(loans):
    """Return a Series: cohort -> number of loans."""
    pass


# Q3
def add_age(emis, loans):
    """Return the EMIs with the cohort of their loan, months_since_start and late (1 or 0)."""
    pass


# Q4
def late_table(emis, loans):
    """Return a table: one row per cohort, one column per month since start, the percent late."""
    pass


# Q5
def second_loans(loans):
    """Return one row per customer: customer_id, cohort (first loan), days_to_second."""
    pass


# Q6
def returned_ever(people):
    """Return a Series: cohort -> percent of customers with a second loan so far."""
    pass


# Q7
def returned_within(people, days, last_cohort):
    """Like Q6, but count only returns within `days` and stop at last_cohort."""
    pass


# Q8
def compare_periods(people, days, early, recent):
    """Return the percent who returned within `days` for two periods, each given as (first, last) cohort."""
    pass
