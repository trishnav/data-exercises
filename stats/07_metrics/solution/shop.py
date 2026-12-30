"""Two metrics every shop watches. Look at README.md for the details of each question."""
import pandas as pd


# Q7
def average_order_value(orders, payments):
    """Return the average amount paid per delivered order, rounded to 2 decimals."""
    delivered = orders[orders["order_status"] == "delivered"]
    paid = payments[payments["order_id"].isin(delivered["order_id"])]
    return round(paid["payment_value"].sum() / len(delivered), 2)


# Q8
def repeat_rate(orders, customers):
    """Return the percent of people with two or more delivered orders, rounded to 1 decimal."""
    delivered = orders[orders["order_status"] == "delivered"].merge(customers, on="customer_id")
    per_person = delivered.groupby("customer_unique_id")["order_id"].count()
    return round((per_person >= 2).mean() * 100, 1)
