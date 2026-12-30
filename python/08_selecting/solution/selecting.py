import pandas as pd


def only_approved(applications):
    """Q1: The applications with status "approved". Keep every column."""
    return applications[applications["status"] == "approved"]


def names_in_city(customers, city):
    """Q2: customer_id and full_name of the customers in one city."""
    return customers.loc[customers["city"] == city, ["customer_id", "full_name"]]


def in_cities(customers, cities):
    """Q3: The customers whose city is in the list `cities`. Keep every column."""
    return customers[customers["city"].isin(cities)]


def strong_salaried(customers):
    """Q4: Salaried customers with a bureau_score of 750 or more. Keep every column."""
    return customers[(customers["occupation"] == "salaried") & (customers["bureau_score"] >= 750)]


def name_contains(customers, text):
    """Q5: Customers whose full_name contains `text`, in any mix of capitals. Keep every column."""
    return customers[customers["full_name"].str.contains(text, case=False)]


def add_score_band(customers):
    """Q6: A copy of customers with a new last column band: low, medium, high or unknown."""
    result = customers.copy()
    result["band"] = "medium"
    result.loc[result["bureau_score"] < 650, "band"] = "low"
    result.loc[result["bureau_score"] >= 750, "band"] = "high"
    result.loc[result["bureau_score"].isna(), "band"] = "unknown"
    return result


def visit_list(loans, products, n):
    """Q7: The n loans with the most money still outstanding, only for some products."""
    chosen = loans[(loans["outstanding"] > 0) & loans["product"].isin(products)]
    chosen = chosen.sort_values(["outstanding", "loan_id"], ascending=[False, True])
    return chosen[["loan_id", "customer_id", "outstanding"]].head(n)
