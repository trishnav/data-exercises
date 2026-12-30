"""Search help pages by meaning. README.md has the details of each question."""
import numpy as np


# Q1
def length(vector):
    """Return the length of a vector."""
    return float(np.sqrt((vector**2).sum()))


# Q2
def similarities(query, vectors):
    """Return the cosine similarity of query with every row of vectors, as one array."""
    lengths = np.sqrt((vectors**2).sum(axis=1)) * length(query)
    return vectors @ query / lengths


# Q3
def top_k(query, vectors, k):
    """Return the positions of the k most similar rows, best first."""
    order = np.argsort(similarities(query, vectors))[::-1]
    return [int(i) for i in order[:k]]


# Q4
def search(query, vectors, texts, k, cutoff=0.0):
    """Return a list of (text, similarity) for the best k texts that reach the cutoff."""
    scores = similarities(query, vectors)
    return [(texts[i], round(float(scores[i]), 2)) for i in top_k(query, vectors, k) if scores[i] >= cutoff]


# Q5
def near_copies(vectors, cutoff):
    """Return every pair of positions (i, j), i before j, that are at least cutoff similar."""
    pairs = []
    for i in range(len(vectors)):
        scores = similarities(vectors[i], vectors)
        for j in range(i + 1, len(vectors)):
            if scores[j] >= cutoff:
                pairs.append((i, j))
    return pairs


# Q6
def guess_topic(query, vectors, topics):
    """Return the topic whose average vector is closest to query."""
    topics = np.array(topics)
    names = sorted(set(topics))
    averages = np.array([vectors[topics == name].mean(axis=0) for name in names])
    return str(names[top_k(query, averages, 1)[0]])


# Q7
def share_found(questions, right, vectors, k):
    """Return the share of questions whose right position is among the best k."""
    found = [r in top_k(q, vectors, k) for q, r in zip(questions, right)]
    return sum(found) / len(found)
