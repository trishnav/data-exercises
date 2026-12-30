"""Measure four versions of the search. Run it: python evaluate.py. It needs no key."""
import pandas as pd

from assistant.chunks import HANDBOOK, by_heading, by_size, load_chunks
from assistant.search import Search

VERSIONS = [
    ("1. 200 words, meaning", by_size, "meaning"),
    ("2. sections, meaning", by_heading, "meaning"),
    ("3. sections, words", by_heading, "words"),
    ("4. sections, both", by_heading, "both"),
]


def one_line(text):
    return " ".join(text.split())


def first_right(found, page, evidence):
    """The rank of the first chunk from the right page that holds the evidence, or None."""
    for rank, chunk in enumerate(found, 1):
        if chunk["page"] == page and one_line(evidence) in one_line(chunk["text"]):
            return rank
    return None


def measure():
    """Return one row per question, with a column of ranks for each version."""
    questions = pd.read_csv(HANDBOOK / "questions.csv")
    covered = questions[questions["page"].notna()].copy()
    for name, split, how in VERSIONS:
        search = Search(load_chunks(split))
        everything = len(search.ids)
        covered[name] = [
            first_right(search.find(row.question, everything, how), row.page, row.evidence)
            for row in covered.itertuples()
        ]
    return covered


def summary(ranks):
    rows = []
    for name, _, _ in VERSIONS:
        column = ranks[name]
        rows.append({
            "version": name,
            "first": int((column <= 1).sum()),
            "in first 3": int((column <= 3).sum()),
            "recall@3": round(float((column <= 3).mean()), 2),
            "MRR": round(float((1 / column).fillna(0).mean()), 2),
        })
    return pd.DataFrame(rows)


if __name__ == "__main__":
    ranks = measure()
    table = summary(ranks)
    table.to_csv("results.csv", index=False)
    print(f"{len(ranks)} questions\n")
    print(table.to_string(index=False))
    last = VERSIONS[-1][0]
    print("\nStill missed by the last version:")
    print(ranks.loc[~(ranks[last] <= 3), ["question_id", "question", last]].to_string(index=False))
