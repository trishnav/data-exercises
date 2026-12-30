"""Find the right chunks for a question. README.md has the details of each question."""
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer


# Q1
def best_first(scores, k):
    """Return the positions of the k highest scores, best first."""
    order = np.argsort(-np.asarray(scores), kind="stable")
    return [int(i) for i in order[:k]]


# Q2
def keyword_scores(question, texts):
    """Return the TF-IDF cosine similarity of the question with each text."""
    vectorizer = TfidfVectorizer(stop_words="english")
    rows = vectorizer.fit_transform(texts)
    return (rows @ vectorizer.transform([question]).T).toarray().ravel()


# Q3
def ranks(scores):
    """Return the rank of each score: 1 for the highest, 2 for the next one, and so on."""
    result = np.empty(len(scores), dtype=int)
    result[best_first(scores, len(scores))] = np.arange(1, len(scores) + 1)
    return result


# Q4
def fuse(first, second, k=60):
    """Join two arrays of ranks into one array of scores."""
    return 1 / (k + np.asarray(first)) + 1 / (k + np.asarray(second))


# Q5
def combined_search(question, question_vector, texts, vectors, k=3):
    """Return the positions of the best k texts, found with words and meaning together."""
    by_words = ranks(keyword_scores(question, texts))
    by_meaning = ranks(vectors @ question_vector)
    return best_first(fuse(by_words, by_meaning), k)


# Q6
def one_per_page(found, pages, k):
    """Return the best k positions, with at most one position from each page."""
    kept, seen = [], set()
    for position in found:
        if pages[position] not in seen:
            kept.append(position)
            seen.add(pages[position])
    return kept[:k]


# Q7
def count_found(questions, question_vectors, chunks, chunk_vectors, k=3):
    """Return how many questions each kind of search answers with the right page in the first k."""
    texts, pages = list(chunks["text"]), list(chunks["page"])
    counts = {"words": 0, "meaning": 0, "both": 0}
    for question, right, vector in zip(questions["question"], questions["page"], question_vectors):
        if not isinstance(right, str):
            continue
        found = {
            "words": best_first(keyword_scores(question, texts), k),
            "meaning": best_first(chunk_vectors @ vector, k),
            "both": combined_search(question, vector, texts, chunk_vectors, k),
        }
        for name, positions in found.items():
            counts[name] += right in [pages[i] for i in positions]
    return counts
