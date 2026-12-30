# Look at README.md for the details of each question.
import pandas as pd


def clean_names(names):
    """Q1: A Series of names with no spaces at the ends, each word starting with a capital."""
    pass


def clean_cities(cities):
    """Q2: The same cleaning for cities, and the old name Gauhati becomes Guwahati."""
    pass


def to_number(amounts):
    """Q3: A Series of text amounts such as "₹1,250.00" as numbers. Missing or unreadable stays missing."""
    pass


def fix_income(customers):
    """Q4: A copy where a monthly_income of 100000 or more is divided by 12."""
    pass


def fill_scores(customers):
    """Q5: A copy with a new last column score_missing (True/False), then missing scores filled with the median."""
    pass


def drop_repeats(customers):
    """Q6: One row per person. Keep the lowest customer_id, and sort by customer_id."""
    pass


def clean_customers(raw):
    """Q7: The whole job: clean names and cities, fix incomes, then drop the repeats."""
    pass
