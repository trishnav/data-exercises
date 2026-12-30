# Look at README.md for the details of each question.
import pandas as pd


def add_branch_name(loans, branches):
    """Q1: Every loan with its branch_name as a new last column. Keep loans whose branch is not in the list."""
    pass


def without_loan(customers, loans):
    """Q2: customer_id and full_name of the customers with no loan, sorted by customer_id."""
    pass


def add_customer_city(loans, customers):
    """Q3: Every loan with its customer's city as a new last column. Raise MergeError if a customer_id repeats."""
    pass


def paid_per_loan(loans, emis):
    """Q4: Columns loan_id, principal, total_paid. One row per loan, 0 when there is no EMI yet."""
    pass


def order_money(items, payments):
    """Q5: Columns order_id, items_total, paid_total. One row per order found in both tables."""
    pass


def match_payments(books, bank):
    """Q6: Columns ref, result. Compare our books with the bank's list, sorted by ref."""
    pass


def branch_report(branches, applications, loans):
    """Q7: Columns branch_name, applications, loans, principal. Every branch, 0 where there is nothing."""
    pass
