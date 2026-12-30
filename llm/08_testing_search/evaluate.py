"""Measure a search with questions that have known answers. README.md has the details of each question."""


def one_line(text):
    """Return the text with every run of spaces and line breaks turned into one space. (Given.)"""
    return " ".join(text.split())


# Q1
def recall_at(ranks, k):
    """Return the share of ranks that are k or better. None means that nothing right was found."""
    pass


# Q2
def mean_reciprocal_rank(ranks):
    """Return the mean of 1 / rank, with 0 for None."""
    pass


# Q3
def is_right(chunk, page, evidence):
    """Return True if the chunk is from the right page and holds the evidence."""
    pass


# Q4
def first_right(found, page, evidence):
    """Return the rank of the first right chunk in the list found, or None."""
    pass


# Q5
def rank_questions(search, questions):
    """Return a list of dictionaries with question_id, kind and rank, for the questions with an answer."""
    pass


# Q6
def recall_by_kind(results, k):
    """Return a dictionary with the recall at k for each kind of question."""
    pass


# Q7
def compare(before, after, k):
    """Return which questions the change fixed and which it broke."""
    pass


# Q8
def decide(before, after, k, smallest=2):
    """Say what to do with the change."""
    pass
