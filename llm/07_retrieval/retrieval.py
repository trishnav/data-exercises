"""Find the right chunks for a question. README.md has the details of each question."""
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer


# Q1
def best_first(scores, k):
    """Return the positions of the k highest scores, best first."""
    pass


# Q2
def keyword_scores(question, texts):
    """Return the TF-IDF cosine similarity of the question with each text."""
    pass


# Q3
def ranks(scores):
    """Return the rank of each score: 1 for the highest, 2 for the next one, and so on."""
    pass


# Q4
def fuse(first, second, k=60):
    """Join two arrays of ranks into one array of scores."""
    pass


# Q5
def combined_search(question, question_vector, texts, vectors, k=3):
    """Return the positions of the best k texts, found with words and meaning together."""
    pass


# Q6
def one_per_page(found, pages, k):
    """Return the best k positions, with at most one position from each page."""
    pass


# Q7
def count_found(questions, question_vectors, chunks, chunk_vectors, k=3):
    """Return how many questions each kind of search answers with the right page in the first k."""
    pass
