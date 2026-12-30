# Look at README.md for the details of each question.
import pandas as pd


def loans_per_product(loans):
    """Q1: Columns product, loans. One row per product, sorted by product."""
    pass


def product_summary(loans):
    """Q2: Columns product, loans, total_principal, average_principal (2 decimals), sorted by product."""
    pass


def big_cities(customers, minimum):
    """Q3: Columns city, customers. Only cities with at least `minimum` customers."""
    pass


def scores_by_occupation(customers):
    """Q4: Columns occupation, customers, with_score, average_score (1 decimal), sorted by occupation."""
    pass


def approval_rates(applications):
    """Q5: Columns channel, applications, approved, approval_rate (percent, 1 decimal), best rate first."""
    pass


def add_branch_share(loans):
    """Q6: A copy of loans with a new last column branch_share: percent of its branch's principal, 2 decimals."""
    pass


def branch_by_product(loans):
    """Q7: A pivot table: a row per branch_id, a column per product, total principal inside, 0 where empty."""
    pass


def weak_months(emis, target):
    """Q8: Columns due_date, due, collected, collection_rate, only where the rate is below `target`."""
    pass
