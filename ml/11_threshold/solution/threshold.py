"""Whom should we call? Look at README.md for the details of each question."""
import numpy as np
import pandas as pd


# Q1
def decide(chance, cutoff):
    """Return 1 where the chance is at least the cutoff, else 0."""
    return (np.asarray(chance) >= cutoff).astype(int)


# Q2
def total_cost(y, flagged, call_cost, miss_cost):
    """Return the cost of all calls plus the cost of all bounces that nobody called about."""
    y, flagged = np.asarray(y), np.asarray(flagged)
    missed = ((y == 1) & (flagged == 0)).sum()
    return flagged.sum() * call_cost + missed * miss_cost


# Q3
def break_even(call_cost, miss_cost):
    """Return the chance from which a call is worth its cost."""
    return call_cost / miss_cost


# Q4
def best_cutoff(y, chance, cutoffs, call_cost, miss_cost):
    """Return the cutoff with the lowest total cost. If two are equal, return the lower cutoff."""
    costs = {c: total_cost(y, decide(chance, c), call_cost, miss_cost) for c in sorted(cutoffs)}
    return min(costs, key=costs.get)


# Q5
def cutoff_for_recall(y, chance, wanted):
    """Return the highest cutoff that still finds at least the wanted share of bounces."""
    y, chance = np.asarray(y), np.asarray(chance)
    for cutoff in sorted(set(chance), reverse=True):
        recall = decide(chance, cutoff)[y == 1].mean()
        if recall >= wanted:
            return float(cutoff)


# Q6
def calibration_table(y, chance, edges):
    """Return one row per group of chances: how many rows, the mean chance and the real share."""
    table = pd.DataFrame({"y": np.asarray(y), "chance": np.asarray(chance)})
    table["group"] = pd.cut(table["chance"], edges)
    return table.groupby("group", observed=True).agg(
        rows=("y", "size"), predicted=("chance", "mean"), actual=("y", "mean")
    )


# Q7
def plan(y_old, chance_old, y_new, chance_new, call_cost, miss_cost):
    """Choose the cutoff on old months, then return its cost on new months next to two simple plans."""
    cutoffs = np.round(np.arange(0.02, 0.61, 0.01), 2)
    cutoff = float(best_cutoff(y_old, chance_old, cutoffs, call_cost, miss_cost))
    everyone, nobody = np.ones(len(y_new), dtype=int), np.zeros(len(y_new), dtype=int)
    return {
        "cutoff": cutoff,
        "call_everyone": total_cost(y_new, everyone, call_cost, miss_cost),
        "call_nobody": total_cost(y_new, nobody, call_cost, miss_cost),
        "use_model": total_cost(y_new, decide(chance_new, cutoff), call_cost, miss_cost),
    }
