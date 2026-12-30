"""Whom should we call? Look at README.md for the details of each question."""
import numpy as np
import pandas as pd


# Q1
def decide(chance, cutoff):
    """Return 1 where the chance is at least the cutoff, else 0."""
    pass


# Q2
def total_cost(y, flagged, call_cost, miss_cost):
    """Return the cost of all calls plus the cost of all bounces that nobody called about."""
    pass


# Q3
def break_even(call_cost, miss_cost):
    """Return the chance from which a call is worth its cost."""
    pass


# Q4
def best_cutoff(y, chance, cutoffs, call_cost, miss_cost):
    """Return the cutoff with the lowest total cost. If two are equal, return the lower cutoff."""
    pass


# Q5
def cutoff_for_recall(y, chance, wanted):
    """Return the highest cutoff that still finds at least the wanted share of bounces."""
    pass


# Q6
def calibration_table(y, chance, edges):
    """Return one row per group of chances: how many rows, the mean chance and the real share."""
    pass


# Q7
def plan(y_old, chance_old, y_new, chance_new, call_cost, miss_cost):
    """Choose the cutoff on old months, then return its cost on new months next to two simple plans."""
    pass
