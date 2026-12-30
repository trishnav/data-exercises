"""Measure a model group by group and write its model card. README.md has the details of each question."""
import pandas as pd

PARTS = ["Purpose", "Not for", "Data", "Results", "Results by group", "Limits", "Owner and date"]


# Q1
def results(rows, cutoff=0.2):
    """Return a dictionary with rows, bounced, flagged_pct, precision and recall."""
    pass


# Q2
def results_by(rows, column, cutoff=0.2):
    """Return a table with the results of question 1 for each group in column."""
    pass


# Q3
def mark_small(table, min_bounced=30):
    """Return a copy of table with a column that says if the group is big enough to judge."""
    pass


# Q4
def weakest_group(table):
    """Return the name of the group with the lowest recall, among the groups that are big enough."""
    pass


# Q5
def to_markdown(table, columns):
    """Return the chosen columns of table as a Markdown table, with the group names first."""
    pass


# Q6
def write_card(title, parts):
    """Return the model card as Markdown, with the parts in the order of PARTS."""
    pass


# Q7
def find_limits(rows, columns, cutoff=0.2, points=10):
    """Return one sentence for each column whose weakest group is far below the total."""
    pass
