"""Mock interview: six pandas questions. Look at README.md for the details."""
import pandas as pd


def second_highest(df, column):
    """Return the second highest different value in a column, or None if there isn't one."""
    pass


def all_copies(df, columns):
    """Return every row whose values in `columns` appear on more than one row."""
    pass


def missing_from(left, right, key):
    """Return the rows of `left` whose `key` does not appear in `right`."""
    pass


def top_n_per_group(df, group, value, n):
    """Return the n rows with the highest `value` in each group."""
    pass


def month_over_month(df, date_column, value_column):
    """Return one row for each month: month, total, change_pct."""
    pass


def product_report(loans, emis):
    """Return one row for each product: product, loans, lent, unpaid_pct. Worst product first."""
    pass
