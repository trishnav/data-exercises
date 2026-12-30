"""The small pieces inside a language model. README.md has the details of each question."""
import numpy as np


# Q1
def count_next(words):
    """Return {word: {next word: how often}} for a list of words."""
    table = {}
    for word, following in zip(words, words[1:]):
        counts = table.setdefault(word, {})
        counts[following] = counts.get(following, 0) + 1
    return table


# Q2
def next_word_chances(table, word):
    """Return {next word: probability}, or {} for a word without followers."""
    counts = table.get(word, {})
    total = sum(counts.values())
    return {following: n / total for following, n in counts.items()}


# Q3
def softmax(scores, temperature=1.0):
    """Turn scores into probabilities that add up to 1, along the last axis."""
    scores = np.asarray(scores, dtype=float) / temperature
    scores = scores - scores.max(axis=-1, keepdims=True)
    powers = np.exp(scores)
    return powers / powers.sum(axis=-1, keepdims=True)


# Q4
def pick_word(words, scores, temperature, rng):
    """Pick the next word. Temperature 0 always takes the highest score."""
    if temperature == 0:
        return words[int(np.argmax(scores))]
    return words[int(rng.choice(len(words), p=softmax(scores, temperature)))]


# Q5
def attention_scores(queries, keys):
    """Return the table of scores: one row per query, one column per key."""
    return queries @ keys.T / np.sqrt(keys.shape[1])


# Q6
def hide_future(scores):
    """Return a copy where no word can look at the words after it."""
    hidden = np.array(scores, dtype=float)
    later = np.triu(np.ones(hidden.shape), k=1) == 1
    hidden[later] = -np.inf
    return hidden


# Q7
def attention(queries, keys, values):
    """Return (new vectors, weights) for words that can only look back."""
    weights = softmax(hide_future(attention_scores(queries, keys)))
    return weights @ values, weights
