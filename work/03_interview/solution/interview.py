"""Eight interview tasks, from scratch. README.md has the details of each question."""
import numpy as np


# Q1
def precision_recall(y, guess):
    """Return (precision, recall) for two lists of 0 and 1."""
    y, guess = np.asarray(y), np.asarray(guess)
    caught = ((y == 1) & (guess == 1)).sum()
    precision = caught / (guess == 1).sum() if (guess == 1).any() else 0.0
    recall = caught / (y == 1).sum() if (y == 1).any() else 0.0
    return float(precision), float(recall)


# Q2
def split(x, y, test_share, seed):
    """Return x_train, x_test, y_train, y_test, after shuffling the rows."""
    order = np.random.default_rng(seed).permutation(len(x))
    size = round(len(x) * test_share)
    test, train = order[:size], order[size:]
    return x[train], x[test], y[train], y[test]


# Q3
def scale(x_train, x_test):
    """Return both tables scaled with the mean and spread of the training rows."""
    mean, spread = x_train.mean(axis=0), x_train.std(axis=0)
    spread = np.where(spread == 0, 1, spread)
    return (x_train - mean) / spread, (x_test - mean) / spread


# Q4
def gini(y):
    """Return the Gini impurity of a list of 0 and 1."""
    if len(y) == 0:
        return 0.0
    share = float(np.mean(y))
    return 1 - share**2 - (1 - share) ** 2


# Q5
def best_cut(x, y):
    """Return (cut, impurity) of the best question "is x at most cut?"."""
    x, y = np.asarray(x), np.asarray(y)
    values = np.unique(x)
    best = None
    for low, high in zip(values, values[1:]):
        cut = (low + high) / 2
        left, right = y[x <= cut], y[x > cut]
        impurity = (len(left) * gini(left) + len(right) * gini(right)) / len(y)
        if best is None or impurity < best[1]:
            best = (float(cut), float(impurity))
    return best


# Q6
def fit_line(x, y, rate=0.1, steps=2000):
    """Return (weight, bias) of the line with the lowest squared error, by gradient descent."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    weight, bias = 0.0, 0.0
    for _ in range(steps):
        error = weight * x + bias - y
        weight -= rate * 2 * (error * x).mean()
        bias -= rate * 2 * error.mean()
    return float(weight), float(bias)


# Q7
def auc(y, scores):
    """Return the chance that a random 1 has a higher score than a random 0."""
    y, scores = np.asarray(y), np.asarray(scores, dtype=float)
    ones, zeros = scores[y == 1], scores[y == 0]
    difference = ones[:, None] - zeros[None, :]
    return float(((difference > 0) + 0.5 * (difference == 0)).mean())


# Q8
def leak_suspects(table, target, limit=0.8):
    """Return the number columns that separate the target suspiciously well alone."""
    suspects = []
    for column in table.select_dtypes("number").columns:
        if column == target:
            continue
        value = auc(table[target], table[column])
        if max(value, 1 - value) >= limit:
            suspects.append(column)
    return suspects
