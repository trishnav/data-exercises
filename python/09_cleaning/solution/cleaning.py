import pandas as pd


def clean_names(names):
    """Q1: A Series of names with no spaces at the ends, each word starting with a capital."""
    return names.str.strip().str.title()


def clean_cities(cities):
    """Q2: The same cleaning for cities, and the old name Gauhati becomes Guwahati."""
    return cities.str.strip().str.title().replace("Gauhati", "Guwahati")


def to_number(amounts):
    """Q3: A Series of text amounts such as "₹1,250.00" as numbers. Missing or unreadable stays missing."""
    plain = amounts.str.replace("₹", "").str.replace(",", "")
    return pd.to_numeric(plain, errors="coerce")


def fix_income(customers):
    """Q4: A copy where a monthly_income of 100000 or more is divided by 12."""
    result = customers.copy()
    yearly = result["monthly_income"] >= 100000
    result.loc[yearly, "monthly_income"] = result.loc[yearly, "monthly_income"] // 12
    return result


def fill_scores(customers):
    """Q5: A copy with a new last column score_missing (True/False), then missing scores filled with the median."""
    result = customers.copy()
    result["score_missing"] = result["bureau_score"].isna()
    result["bureau_score"] = result["bureau_score"].fillna(result["bureau_score"].median())
    return result


def drop_repeats(customers):
    """Q6: One row per person. Keep the lowest customer_id, and sort by customer_id."""
    ordered = customers.sort_values("customer_id")
    same_person = ["full_name", "city", "monthly_income", "joined_on"]
    return ordered.drop_duplicates(subset=same_person, keep="first")


def clean_customers(raw):
    """Q7: The whole job: clean names and cities, fix incomes, then drop the repeats."""
    result = raw.copy()
    result["full_name"] = clean_names(result["full_name"])
    result["city"] = clean_cities(result["city"])
    result = fix_income(result)
    return drop_repeats(result)
