"""Save a model, load it again and use it safely. See README.md for the details of each question."""
import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ["past_bounces", "bounced_last", "bureau_score", "emi_to_income"]
LIMITS = {"past_bounces": (0, 60), "bounced_last": (0, 1), "bureau_score": (300, 900), "emi_to_income": (0, 2)}


# Q1
def train_model(emis):
    """Return one fitted pipeline: fill gaps with the median, scale, logistic regression."""
    model = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(), LogisticRegression(max_iter=1000))
    return model.fit(emis[FEATURES], emis["bounced"])


# Q2
def save_pack(model, path):
    """Save a dictionary with the model, its features and the scikit-learn version."""
    joblib.dump({"model": model, "features": FEATURES, "sklearn": sklearn.__version__}, path)


# Q3
def same_predictions(model, path, rows):
    """Load the pack and return True if its model predicts the same as the one in memory."""
    pack = joblib.load(path)
    old = model.predict_proba(rows[FEATURES])
    new = pack["model"].predict_proba(rows[pack["features"]])
    return bool(np.allclose(old, new))


# Q4
def version_warning(pack):
    """Return a warning sentence if the model was saved with another version, else an empty string."""
    if pack["sklearn"] == sklearn.__version__:
        return ""
    return f"Saved with scikit-learn {pack['sklearn']}, but this is {sklearn.__version__}. Train the model again."


# Q5
def find_problems(values):
    """Return a list of sentences, one for each value that is missing or out of range."""
    problems = []
    for name, (low, high) in LIMITS.items():
        if name not in values:
            problems.append(f"{name} is missing")
        elif values[name] is None and name == "bureau_score":
            continue
        elif not isinstance(values[name], (int, float)):
            problems.append(f"{name} must be a number")
        elif not low <= values[name] <= high:
            problems.append(f"{name} must be between {low} and {high}")
    return problems


# Q6
def predict_risk(pack, values):
    """Check the values, then return the risk as a number from 0 to 1. Raise ValueError for bad values."""
    problems = find_problems(values)
    if problems:
        raise ValueError("; ".join(problems))
    row = pd.DataFrame([values])[pack["features"]].astype(float)
    return round(float(pack["model"].predict_proba(row)[0, 1]), 3)
