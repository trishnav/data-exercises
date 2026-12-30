"""Watch a live model: has the world changed since it was trained? README.md has the details of each question."""
import numpy as np
import pandas as pd


# Q1
def monthly_share(rows, column, value):
    """Return a Series with, for each month, the percent of rows where column equals value."""
    pass


# Q2
def psi(old, new):
    """Return the population stability index of two lists of shares."""
    pass


# Q3
def psi_categories(old, new):
    """Return the PSI of two Series of categories."""
    pass


# Q4
def psi_numbers(old, new):
    """Return the PSI of two Series of numbers, cut into five groups at the quintiles of old."""
    pass


# Q5
def drift_report(old, new, columns):
    """Return a table with the PSI and a verdict for each column, the largest PSI first."""
    pass


# Q6
def with_final_labels(rows, today, wait_days=30):
    """Return the rows that were due at least wait_days before today."""
    pass


# Q7
def expected_and_real(rows, group):
    """Return a table per group: rows, expected and real percent of bounces, and the gap."""
    pass


# Q8
def advice(report, table, max_gap, min_rows):
    """Return what the team should do next."""
    pass
