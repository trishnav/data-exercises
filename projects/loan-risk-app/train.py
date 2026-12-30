"""Train the models, compare them, choose a cutoff, check the groups and save model.joblib.

Run it with: python train.py
"""
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from loan_model import FEATURES, make_features

HERE = Path(__file__).resolve().parent
COST_MISSED = 50_000  # we say yes, and the client does not pay
COST_REFUSED = 10_000  # we stop a client who would have paid


def load_clients():
    """Use data/card_clients.csv next to this file, or the copy in data-exercises."""
    for path in [HERE / "data" / "card_clients.csv", HERE.parents[1] / "data" / "cards" / "card_clients.csv"]:
        if path.exists():
            return pd.read_csv(path)
    raise SystemExit("Copy card_clients.csv into the data folder first.")


def split(clients):
    """60% to learn, 20% to choose, 20% for the final test."""
    rest, test = train_test_split(clients, test_size=0.2, random_state=42, stratify=clients["defaulted"])
    train, valid = train_test_split(rest, test_size=0.25, random_state=42, stratify=rest["defaulted"])
    return train, valid, test


def cost(actual, flagged):
    missed = ((actual == 1) & ~flagged).sum()
    refused = ((actual == 0) & flagged).sum()
    return int(missed * COST_MISSED + refused * COST_REFUSED)


def group_table(actual, flagged, group):
    rows = {}
    for name in sorted(group.unique()):
        here = group == name
        good, bad = here & (actual == 0), here & (actual == 1)
        rows[name] = {
            "clients": here.sum(),
            "missed a payment %": 100 * actual[here].mean(),
            "stopped %": 100 * flagged[here].mean(),
            "good clients stopped %": 100 * flagged[good].mean(),
            "missed payments caught %": 100 * flagged[bad].mean(),
        }
    return pd.DataFrame(rows).T.round(1)


def main(save_to=HERE / "model.joblib"):
    clients = load_clients()
    train, valid, test = split(clients)
    X = {name: make_features(part) for name, part in [("train", train), ("valid", valid), ("test", test)]}

    print("Average precision on the validation set")
    print(f"  baseline, the share of missed payments: {valid['defaulted'].mean():.3f}")
    print(f"  one simple rule, months late now:       "
          f"{average_precision_score(valid['defaulted'], X['valid']['late_now']):.3f}")
    models = {
        "logistic regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
        "boosted trees": HistGradientBoostingClassifier(
            learning_rate=0.05, max_iter=150, max_leaf_nodes=8, random_state=0),
    }
    scores = {}
    for name, model in models.items():
        model.fit(X["train"], train["defaulted"])
        scores[name] = average_precision_score(valid["defaulted"], model.predict_proba(X["valid"])[:, 1])
        print(f"  {name + ':':<39} {scores[name]:.3f}")
    best = max(scores, key=scores.get)
    model = models[best]

    risk = model.predict_proba(X["valid"])[:, 1]
    cutoffs = np.arange(5, 61) / 100
    costs = [cost(valid["defaulted"], risk >= c) for c in cutoffs]
    cutoff = float(cutoffs[int(np.argmin(costs))])
    print(f"\nChosen model: {best}. Cheapest cutoff on the validation set: {cutoff:.2f}")

    print("\nThe test set, used once")
    actual = test["defaulted"]
    risk = model.predict_proba(X["test"])[:, 1]
    flagged = pd.Series(risk >= cutoff, index=test.index)
    print(f"  average precision {average_precision_score(actual, risk):.3f}")
    print(f"  precision {precision_score(actual, flagged):.3f}, recall {recall_score(actual, flagged):.3f}, "
          f"stopped {flagged.mean():.1%}")
    everyone = pd.Series(False, index=test.index)
    for name, decision in [("say yes to everyone", everyone), ("stop everyone who is late now", X["test"]["late_now"] > 0),
                           ("our model", flagged)]:
        print(f"  cost per client, {name}: {cost(actual, decision) / len(test):,.0f}")

    ages = pd.cut(test["age"], [0, 29, 44, 120], labels=["29 and under", "30 to 44", "45 and over"]).astype(str)
    print("\n", group_table(actual, flagged, test["sex"].map({1: "men", 2: "women"})).to_string(), sep="")
    print("\n", group_table(actual, flagged, ages).to_string(), sep="")

    pack = {
        "model": model,
        "features": FEATURES,
        "typical": X["train"][train["defaulted"] == 0].median().to_dict(),
        "cutoff": cutoff,
        "average_precision": float(average_precision_score(actual, risk)),
        "sklearn": sklearn.__version__,
    }
    joblib.dump(pack, save_to, compress=3)
    print(f"\nSaved {Path(save_to).name}")
    return pack


if __name__ == "__main__":
    main()
