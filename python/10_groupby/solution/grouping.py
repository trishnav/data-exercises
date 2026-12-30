import pandas as pd


def loans_per_product(loans):
    """Q1: Columns product, loans. One row per product, sorted by product."""
    return loans.groupby("product").size().reset_index(name="loans")


def product_summary(loans):
    """Q2: Columns product, loans, total_principal, average_principal (2 decimals), sorted by product."""
    return loans.groupby("product", as_index=False).agg(
        loans=("loan_id", "count"),
        total_principal=("principal", "sum"),
        average_principal=("principal", "mean"),
    ).round(2)


def big_cities(customers, minimum):
    """Q3: Columns city, customers. Only cities with at least `minimum` customers."""
    counts = customers.groupby("city").size().reset_index(name="customers")
    counts = counts[counts["customers"] >= minimum]
    return counts.sort_values(["customers", "city"], ascending=[False, True])


def scores_by_occupation(customers):
    """Q4: Columns occupation, customers, with_score, average_score (1 decimal), sorted by occupation."""
    return customers.groupby("occupation", as_index=False).agg(
        customers=("customer_id", "size"),
        with_score=("bureau_score", "count"),
        average_score=("bureau_score", "mean"),
    ).round(1)


def approval_rates(applications):
    """Q5: Columns channel, applications, approved, approval_rate (percent, 1 decimal), best rate first."""
    marked = applications.copy()
    marked["is_approved"] = marked["status"] == "approved"
    result = marked.groupby("channel", as_index=False).agg(
        applications=("app_id", "count"),
        approved=("is_approved", "sum"),
    )
    result["approval_rate"] = (result["approved"] / result["applications"] * 100).round(1)
    return result.sort_values(["approval_rate", "channel"], ascending=[False, True])


def add_branch_share(loans):
    """Q6: A copy of loans with a new last column branch_share: percent of its branch's principal, 2 decimals."""
    result = loans.copy()
    branch_total = result.groupby("branch_id")["principal"].transform("sum")
    result["branch_share"] = (result["principal"] / branch_total * 100).round(2)
    return result


def branch_by_product(loans):
    """Q7: A pivot table: a row per branch_id, a column per product, total principal inside, 0 where empty."""
    return loans.pivot_table(index="branch_id", columns="product", values="principal", aggfunc="sum", fill_value=0)


def weak_months(emis, target):
    """Q8: Columns due_date, due, collected, collection_rate, only where the rate is below `target`."""
    result = emis.groupby("due_date", as_index=False).agg(
        due=("amount_due", "sum"),
        collected=("amount_paid", "sum"),
    )
    result["collection_rate"] = (result["collected"] / result["due"] * 100).round(1)
    return result[result["collection_rate"] < target]
