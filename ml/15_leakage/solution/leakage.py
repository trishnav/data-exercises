"""Find the leaks and remove them. Look at README.md for the details of each question."""
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.model_selection import GroupKFold, KFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

# Given: honest columns, and a function that builds the table with leaks. You don't need to change this part.
HONEST = ["emi_no", "past_bounces", "bounced_last", "bureau_score", "emi_to_income", "amount_due"]


def build_table(features, emis, loans):
    """Join the three tables of Luit Finance and add new columns, some of them leaks."""
    table = features.merge(emis[["emi_id", "paid_on", "amount_paid"]], on="emi_id")
    table = table.merge(loans[["loan_id", "customer_id", "disbursed_on", "outstanding"]], on="loan_id")
    due = pd.to_datetime(table["due_date"])
    table["days_late"] = (pd.to_datetime(table["paid_on"]) - due).dt.days
    table["loan_age_days"] = (due - pd.to_datetime(table["disbursed_on"])).dt.days
    table["loan_bounce_rate"] = table.groupby("loan_id")["bounced"].transform("mean")
    return table


def make_model():
    """Return an unfitted Pipeline for number columns."""
    return Pipeline([
        ("fill", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
        ("model", LogisticRegression()),
    ])


# Q1
def known_too_late():
    """Return a list with the new columns that you can't know before the due date."""
    return ["amount_paid", "outstanding", "days_late", "loan_bounce_rate"]


# Q2
def score_alone(table, column):
    """Return the average precision of one column alone, high to low or low to high, whichever is better."""
    values = table[column].fillna(table[column].median())
    y = table["bounced"]
    return round(float(max(average_precision_score(y, values), average_precision_score(y, -values))), 2)


# Q3
def suspects(table, columns, limit):
    """Return the columns whose score alone is at least the limit, highest score first."""
    scores = pd.Series({column: score_alone(table, column) for column in columns})
    return list(scores[scores >= limit].sort_values(ascending=False).index)


# Q4
def shared_customers(train, valid):
    """Return the share of the rows in valid whose customer also appears in train."""
    return round(float(valid["customer_id"].isin(train["customer_id"]).mean()), 2)


# Q5
def honest_bounce_rate(table):
    """Return the share of the earlier EMIs of the loan that bounced. The first EMI gets 0."""
    earlier = table["emi_no"] - 1
    return (table["past_bounces"] / earlier).where(earlier > 0, 0)


# Q6
def fill_missing(train, valid, column):
    """Fill the gaps of both tables with the median of train. Return two new Series."""
    middle = train[column].median()
    return train[column].fillna(middle), valid[column].fillna(middle)


# Q7
def mixed_and_grouped(table, columns):
    """Return the mean average precision with mixed folds and with customers kept together."""
    forest = Pipeline([
        ("fill", SimpleImputer(strategy="median")),
        ("model", RandomForestClassifier(n_estimators=60, random_state=0)),
    ])
    X, y = table[columns], table["bounced"]
    mixed = cross_val_score(forest, X, y, cv=KFold(5, shuffle=True, random_state=0), scoring="average_precision")
    grouped = cross_val_score(
        forest, X, y, cv=GroupKFold(5), groups=table["customer_id"], scoring="average_precision"
    )
    return {"mixed": round(float(mixed.mean()), 2), "grouped": round(float(grouped.mean()), 2)}


# Q8
def before_and_after(table):
    """Score the model with every new column, and again without the leaks."""
    train = table[table["due_date"] < "2026-05-01"]
    valid = table[(table["due_date"] >= "2026-05-01") & (table["due_date"] < "2026-08-01")]
    new = ["amount_paid", "outstanding", "days_late", "loan_age_days", "loan_bounce_rate"]
    clean = [column for column in new if column not in known_too_late()]
    result = {}
    for name, columns in [("with_leaks", HONEST + new), ("without_leaks", HONEST + clean)]:
        model = make_model().fit(train[columns], train["bounced"])
        chance = model.predict_proba(valid[columns])[:, 1]
        result[name] = round(float(average_precision_score(valid["bounced"], chance)), 2)
    return result
