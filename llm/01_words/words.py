"""Turn complaints into numbers and send each one to the right team. README.md has the details of each question."""
import re

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline


# Q1
def words(text):
    """Return the list of words in text, in small letters."""
    pass


# Q2
def build_vocabulary(texts):
    """Return every different word of all texts, sorted from A to Z."""
    pass


# Q3
def count_vector(text, vocabulary):
    """Return an array with how often each vocabulary word is in text."""
    pass


# Q4
def idf(texts, vocabulary):
    """Return an array with the weight of each vocabulary word. Rare words weigh more."""
    pass


# Q5
def cosine(a, b):
    """Return the cosine similarity of two vectors, or 0.0 if one of them is all zeros."""
    pass


# Q6
def most_similar(text, texts):
    """Return the text in texts that is closest to text, with TF-IDF and cosine."""
    pass


# Q7
def train_router(texts, teams):
    """Return a fitted scikit-learn pipeline that predicts the team from the text."""
    pass


# Q8
def route(model, text, cutoff):
    """Return the predicted team, or "a person" if the model is not sure enough."""
    pass
