"""The small pieces inside a language model. README.md has the details of each question."""
import numpy as np


# Q1
def count_next(words):
    """Return {word: {next word: how often}} for a list of words."""
    pass


# Q2
def next_word_chances(table, word):
    """Return {next word: probability}, or {} for a word without followers."""
    pass


# Q3
def softmax(scores, temperature=1.0):
    """Turn scores into probabilities that add up to 1, along the last axis."""
    pass


# Q4
def pick_word(words, scores, temperature, rng):
    """Pick the next word. Temperature 0 always takes the highest score."""
    pass


# Q5
def attention_scores(queries, keys):
    """Return the table of scores: one row per query, one column per key."""
    pass


# Q6
def hide_future(scores):
    """Return a copy where no word can look at the words after it."""
    pass


# Q7
def attention(queries, keys, values):
    """Return (new vectors, weights) for words that can only look back."""
    pass
