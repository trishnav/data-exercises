"""Measure a search with questions that have known answers. README.md has the details of each question."""


def one_line(text):
    """Return the text with every run of spaces and line breaks turned into one space. (Given.)"""
    return " ".join(text.split())


# Q1
def recall_at(ranks, k):
    """Return the share of ranks that are k or better. None means that nothing right was found."""
    return sum(rank is not None and rank <= k for rank in ranks) / len(ranks)


# Q2
def mean_reciprocal_rank(ranks):
    """Return the mean of 1 / rank, with 0 for None."""
    return sum(0 if rank is None else 1 / rank for rank in ranks) / len(ranks)


# Q3
def is_right(chunk, page, evidence):
    """Return True if the chunk is from the right page and holds the evidence."""
    return chunk["page"] == page and one_line(evidence) in one_line(chunk["text"])


# Q4
def first_right(found, page, evidence):
    """Return the rank of the first right chunk in the list found, or None."""
    for rank, chunk in enumerate(found, 1):
        if is_right(chunk, page, evidence):
            return rank
    return None


# Q5
def rank_questions(search, questions):
    """Return a list of dictionaries with question_id, kind and rank, for the questions with an answer."""
    results = []
    for row in questions[questions["page"].notna()].itertuples():
        rank = first_right(search(row.question), row.page, row.evidence)
        results.append({"question_id": row.question_id, "kind": row.kind, "rank": rank})
    return results


# Q6
def recall_by_kind(results, k):
    """Return a dictionary with the recall at k for each kind of question."""
    kinds = sorted({result["kind"] for result in results})
    return {kind: round(recall_at([r["rank"] for r in results if r["kind"] == kind], k), 2) for kind in kinds}


# Q7
def compare(before, after, k):
    """Return which questions the change fixed and which it broke."""
    def found(results):
        return {r["question_id"] for r in results if r["rank"] is not None and r["rank"] <= k}

    old, new = found(before), found(after)
    return {"fixed": sorted(new - old), "broken": sorted(old - new)}


# Q8
def decide(before, after, k, smallest=2):
    """Say what to do with the change."""
    change = compare(before, after, k)
    gain = len(change["fixed"]) - len(change["broken"])
    if gain >= smallest:
        return "keep the change"
    if gain <= -smallest:
        return "go back"
    return "no clear difference"
