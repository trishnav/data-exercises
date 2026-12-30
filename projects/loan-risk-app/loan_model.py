"""Everything the app and the training script share. No Streamlit in here, so it is easy to test."""
import pandas as pd

FEATURES = ["credit_limit", "late_now", "late_before", "months_late", "worst_delay", "bill", "paid"]
STATUS = ["status_sep", "status_aug", "status_jul", "status_jun", "status_may", "status_apr"]


def make_features(clients):
    """Turn the raw table into the seven columns the model uses."""
    late = clients[STATUS].clip(lower=0)  # -2, -1 and 0 all mean "not late"
    return pd.DataFrame({
        "credit_limit": clients["credit_limit"],
        "late_now": late["status_sep"],
        "late_before": late["status_aug"],
        "months_late": (late > 0).sum(axis=1),
        "worst_delay": late.max(axis=1),
        "bill": clients["bill_sep"],
        "paid": clients["paid_sep"],
    })[FEATURES]


def find_problems(client):
    """Return a list of sentences about values that can't be right. An empty list means all is well."""
    problems = [f"{name} is missing" for name in FEATURES if client.get(name) is None]
    if problems:
        return problems
    if not 10_000 <= client["credit_limit"] <= 1_000_000:
        problems.append("The credit limit must be between 10,000 and 1,000,000. The model saw nothing outside it.")
    if client["paid"] < 0:
        problems.append("The last payment can't be negative.")
    if not 0 <= client["months_late"] <= 6:
        problems.append("The number of late months must be between 0 and 6.")
    if client["worst_delay"] < max(client["late_now"], client["late_before"]):
        problems.append("The longest delay can't be shorter than the delay now or one month ago.")
    seen = (client["late_now"] > 0) + (client["late_before"] > 0)
    if client["months_late"] < seen:
        problems.append("The number of late months is smaller than the late months you entered.")
    if (client["months_late"] == 0) != (client["worst_delay"] == 0):
        problems.append("Late months and longest delay must both be 0, or both be more than 0.")
    return problems


def predict_risk(pack, client):
    """Return the risk from 0 to 1 that this client misses the next payment."""
    problems = find_problems(client)
    if problems:
        raise ValueError(" ".join(problems))
    row = pd.DataFrame([client])[pack["features"]]
    return float(pack["model"].predict_proba(row)[0, 1])


def explain(pack, client):
    """How much each value moves the risk, compared with a typical client who paid. Biggest first."""
    row = pd.DataFrame([client])[pack["features"]].astype(float)
    risk = pack["model"].predict_proba(row)[0, 1]
    effects = {}
    for name in pack["features"]:
        changed = row.copy()
        changed[name] = pack["typical"][name]
        effects[name] = float(risk - pack["model"].predict_proba(changed)[0, 1])
    return pd.Series(effects).sort_values(key=abs, ascending=False)


def months(number):
    return "1 month" if number == 1 else f"{number:.0f} months"


def in_words(name, client):
    """Say one value as a sentence that a customer understands."""
    value = client[name]
    return {
        "credit_limit": f"The credit limit is {value:,.0f}.",
        "late_now": f"The latest payment is {months(value)} late." if value else "The latest payment is not late.",
        "late_before": f"One month ago, the payment was {months(value)} late." if value
        else "One month ago, the payment was not late.",
        "months_late": f"Payments were late in {value:.0f} of the last 6 months.",
        "worst_delay": f"The longest delay in the last 6 months was {months(value)}." if value
        else "There was no delay in the last 6 months.",
        "bill": f"The latest bill is {value:,.0f}.",
        "paid": f"The last payment was {value:,.0f}.",
    }[name]


def main_reasons(pack, client, top=3, smallest=0.01):
    """Return two lists of sentences: what raises the risk, and what lowers it."""
    effects = explain(pack, client)
    raises = [in_words(n, client) for n, e in effects.items() if e >= smallest]
    lowers = [in_words(n, client) for n, e in effects.items() if e <= -smallest]
    return raises[:top], lowers[:top]
