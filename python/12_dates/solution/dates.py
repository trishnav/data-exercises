import pandas as pd


def parse_dates(texts):
    """Q1: A Series of day-first texts such as "05-12-2025" as real dates."""
    return pd.to_datetime(texts, format="%d-%m-%Y")


def parse_mixed(texts):
    """Q2: Day-first dates in several styles as real dates. Text that is no date becomes missing."""
    return pd.to_datetime(texts, format="mixed", dayfirst=True, errors="coerce")


def weekday_counts(dates):
    """Q3: A Series: how many dates fall on each weekday, Monday to Sunday, 0 when there are none."""
    week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return dates.dt.day_name().value_counts().reindex(week, fill_value=0)


def add_days_late(emis):
    """Q4: A copy of emis with a new last column days_late. Early is 0, not paid is missing."""
    result = emis.copy()
    gap = pd.to_datetime(result["paid_on"]) - pd.to_datetime(result["due_date"])
    result["days_late"] = gap.dt.days.clip(lower=0)
    return result


def decision_days(applications):
    """Q5: Columns month, decided, average_days (1 decimal), by the month of applied_on."""
    decided = applications[applications["decided_on"].notna()].copy()
    applied_on = pd.to_datetime(decided["applied_on"])
    decided["month"] = applied_on.dt.to_period("M").astype("str")
    decided["days"] = (pd.to_datetime(decided["decided_on"]) - applied_on).dt.days
    return decided.groupby("month", as_index=False).agg(
        decided=("app_id", "count"), average_days=("days", "mean")
    ).round(1)


def monthly_lending(loans):
    """Q6: Columns month, principal, change. Every month from first to last, 0 when nothing was lent."""
    dated = loans.copy()
    dated["month"] = pd.to_datetime(dated["disbursed_on"])
    result = dated.resample("MS", on="month")["principal"].sum().reset_index()
    result["change"] = result["principal"].diff()
    result["month"] = result["month"].dt.strftime("%Y-%m")
    return result


def late_orders(orders):
    """Q7: Columns month, delivered, late_pct (1 decimal), by the month of purchase."""
    done = orders[orders["order_delivered_customer_date"].notna()].copy()
    arrived = pd.to_datetime(done["order_delivered_customer_date"]).dt.normalize()
    promised = pd.to_datetime(done["order_estimated_delivery_date"])
    done["is_late"] = arrived > promised
    done["month"] = pd.to_datetime(done["order_purchase_timestamp"]).dt.to_period("M").astype("str")
    result = done.groupby("month", as_index=False).agg(
        delivered=("order_id", "count"), late_pct=("is_late", "mean")
    )
    result["late_pct"] = (result["late_pct"] * 100).round(1)
    return result
