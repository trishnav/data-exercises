"""Measure a model group by group and write its model card. README.md has the details of each question."""
import pandas as pd

PARTS = ["Purpose", "Not for", "Data", "Results", "Results by group", "Limits", "Owner and date"]


# Q1
def results(rows, cutoff=0.2):
    """Return a dictionary with rows, bounced, flagged_pct, precision and recall."""
    flagged = rows["chance"] >= cutoff
    bounced = rows["bounced"] == 1
    caught = (flagged & bounced).sum()
    return {
        "rows": len(rows),
        "bounced": int(bounced.sum()),
        "flagged_pct": round(float(flagged.mean()) * 100, 1),
        "precision": round(float(caught / flagged.sum()) * 100, 1) if flagged.any() else None,
        "recall": round(float(caught / bounced.sum()) * 100, 1) if bounced.any() else None,
    }


# Q2
def results_by(rows, column, cutoff=0.2):
    """Return a table with the results of question 1 for each group in column."""
    return pd.DataFrame({name: results(group, cutoff) for name, group in rows.groupby(column)}).T


# Q3
def mark_small(table, min_bounced=30):
    """Return a copy of table with a column that says if the group is big enough to judge."""
    table = table.copy()
    table["enough"] = table["bounced"] >= min_bounced
    return table


# Q4
def weakest_group(table):
    """Return the name of the group with the lowest recall, among the groups that are big enough."""
    enough = table[table["enough"].astype(bool)]
    return enough["recall"].astype(float).idxmin()


# Q5
def to_markdown(table, columns):
    """Return the chosen columns of table as a Markdown table, with the group names first."""
    lines = ["| group | " + " | ".join(columns) + " |", "|" + "---|" * (len(columns) + 1)]
    for name, row in table.iterrows():
        lines.append(f"| {name} | " + " | ".join(str(row[column]) for column in columns) + " |")
    return "\n".join(lines)


# Q6
def write_card(title, parts):
    """Return the model card as Markdown, with the parts in the order of PARTS."""
    missing = [name for name in PARTS if not parts.get(name, "").strip()]
    if missing:
        raise ValueError("These parts are missing or empty: " + ", ".join(missing))
    return "\n\n".join([f"# {title}"] + [f"## {name}\n\n{parts[name].strip()}" for name in PARTS]) + "\n"


# Q7
def find_limits(rows, columns, cutoff=0.2, points=10):
    """Return one sentence for each column whose weakest group is far below the total."""
    total = results(rows, cutoff)["recall"]
    sentences = []
    for column in columns:
        table = mark_small(results_by(rows, column, cutoff))
        name = weakest_group(table)
        recall = table.loc[name, "recall"]
        if total - recall >= points:
            sentences.append(f"For {column} {name}, the model finds {recall}% of the bounces. For all rows it is {total}%.")
    return sentences
