"""Turn complaints into numbers and send each one to the right team. README.md has the details of each question."""
import re

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline


# Q1
def words(text):
    """Return the list of words in text, in small letters."""
    return re.findall(r"[a-z0-9]+", text.lower())


# Q2
def build_vocabulary(texts):
    """Return every different word of all texts, sorted from A to Z."""
    return sorted({word for text in texts for word in words(text)})


# Q3
def count_vector(text, vocabulary):
    """Return an array with how often each vocabulary word is in text."""
    found = words(text)
    return np.array([found.count(word) for word in vocabulary])


# Q4
def idf(texts, vocabulary):
    """Return an array with the weight of each vocabulary word. Rare words weigh more."""
    counts = np.array([count_vector(text, vocabulary) for text in texts])
    texts_with_word = (counts > 0).sum(axis=0)
    return np.log((1 + len(texts)) / (1 + texts_with_word)) + 1


# Q5
def cosine(a, b):
    """Return the cosine similarity of two vectors, or 0.0 if one of them is all zeros."""
    lengths = np.sqrt((a**2).sum()) * np.sqrt((b**2).sum())
    if lengths == 0:
        return 0.0
    return float((a * b).sum() / lengths)


# Q6
def most_similar(text, texts):
    """Return the text in texts that is closest to text, with TF-IDF and cosine."""
    vocabulary = build_vocabulary(texts)
    weights = idf(texts, vocabulary)
    target = count_vector(text, vocabulary) * weights
    scores = [cosine(target, count_vector(other, vocabulary) * weights) for other in texts]
    return texts[int(np.argmax(scores))]


# Q7
def train_router(texts, teams):
    """Return a fitted scikit-learn pipeline that predicts the team from the text."""
    model = make_pipeline(TfidfVectorizer(), LogisticRegression(max_iter=1000))
    return model.fit(texts, teams)


# Q8
def route(model, text, cutoff):
    """Return the predicted team, or "a person" if the model is not sure enough."""
    chances = model.predict_proba([text])[0]
    if chances.max() < cutoff:
        return "a person"
    return str(model.classes_[chances.argmax()])
