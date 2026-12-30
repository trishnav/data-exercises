import pandas as pd


def add_branch_name(loans, branches):
    """Q1: Every loan with its branch_name as a new last column. Keep loans whose branch is not in the list."""
    return loans.merge(branches[["branch_id", "branch_name"]], on="branch_id", how="left")


def without_loan(customers, loans):
    """Q2: customer_id and full_name of the customers with no loan, sorted by customer_id."""
    borrowers = loans[["customer_id"]].drop_duplicates()
    both = customers.merge(borrowers, on="customer_id", how="left", indicator=True)
    result = both.loc[both["_merge"] == "left_only", ["customer_id", "full_name"]]
    return result.sort_values("customer_id")


def add_customer_city(loans, customers):
    """Q3: Every loan with its customer's city as a new last column. Raise MergeError if a customer_id repeats."""
    return loans.merge(
        customers[["customer_id", "city"]], on="customer_id", how="left", validate="many_to_one"
    )


def paid_per_loan(loans, emis):
    """Q4: Columns loan_id, principal, total_paid. One row per loan, 0 when there is no EMI yet."""
    paid = emis.groupby("loan_id", as_index=False).agg(total_paid=("amount_paid", "sum"))
    result = loans[["loan_id", "principal"]].merge(paid, on="loan_id", how="left", validate="one_to_one")
    result["total_paid"] = result["total_paid"].fillna(0).astype(int)
    return result


def order_money(items, payments):
    """Q5: Columns order_id, items_total, paid_total. One row per order found in both tables."""
    items = items.copy()
    items["line_total"] = items["price"] + items["freight_value"]
    sold = items.groupby("order_id", as_index=False).agg(items_total=("line_total", "sum"))
    paid = payments.groupby("order_id", as_index=False).agg(paid_total=("payment_value", "sum"))
    return sold.merge(paid, on="order_id", how="inner", validate="one_to_one").round(2)


def match_payments(books, bank):
    """Q6: Columns ref, result. Compare our books with the bank's list, sorted by ref."""
    both = books.merge(bank, on="ref", how="outer", suffixes=("_books", "_bank"), indicator=True)
    both["result"] = "matched"
    both.loc[both["amount_books"] != both["amount_bank"], "result"] = "amount differs"
    both.loc[both["_merge"] == "left_only", "result"] = "missing in bank"
    both.loc[both["_merge"] == "right_only", "result"] = "missing in books"
    return both[["ref", "result"]].sort_values("ref")


def branch_report(branches, applications, loans):
    """Q7: Columns branch_name, applications, loans, principal. Every branch, 0 where there is nothing."""
    asked = applications.groupby("branch_id", as_index=False).agg(applications=("app_id", "count"))
    lent = loans.groupby("branch_id", as_index=False).agg(loans=("loan_id", "count"), principal=("principal", "sum"))
    result = branches[["branch_id", "branch_name"]].merge(asked, on="branch_id", how="left", validate="one_to_one")
    result = result.merge(lent, on="branch_id", how="left", validate="one_to_one")
    numbers = ["applications", "loans", "principal"]
    result[numbers] = result[numbers].fillna(0).astype(int)
    result = result.sort_values(["principal", "branch_name"], ascending=[False, True])
    return result[["branch_name", "applications", "loans", "principal"]]
