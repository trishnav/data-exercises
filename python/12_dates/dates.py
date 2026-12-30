# Look at README.md for the details of each question.
import pandas as pd


def parse_dates(texts):
    """Q1: A Series of day-first texts such as "05-12-2025" as real dates."""
    pass


def parse_mixed(texts):
    """Q2: Day-first dates in several styles as real dates. Text that is no date becomes missing."""
    pass


def weekday_counts(dates):
    """Q3: A Series: how many dates fall on each weekday, Monday to Sunday, 0 when there are none."""
    pass


def add_days_late(emis):
    """Q4: A copy of emis with a new last column days_late. Early is 0, not paid is missing."""
    pass


def decision_days(applications):
    """Q5: Columns month, decided, average_days (1 decimal), by the month of applied_on."""
    pass


def monthly_lending(loans):
    """Q6: Columns month, principal, change. Every month from first to last, 0 when nothing was lent."""
    pass


def late_orders(orders):
    """Q7: Columns month, delivered, late_pct (1 decimal), by the month of purchase."""
    pass
