"""Work with a list of payments. See README.md for the details."""


def total(amounts):
    """Return the sum of a list of numbers."""
    return sum(amounts)


def big_payments(payments, limit):
    """Return the shop names of payments above the limit."""
    return [p["shop"] for p in payments if p["amount"] > limit]


def successful(payments):
    """Return a new list with only the successful payments."""
    return [p for p in payments if p["status"] == "SUCCESS"]


def count_by_status(payments):
    """Return a dictionary: status -> number of payments."""
    counts = {}
    for p in payments:
        counts[p["status"]] = counts.get(p["status"], 0) + 1
    return counts


def total_by_shop(payments):
    """Return a dictionary: shop -> total of its successful payments."""
    totals = {}
    for p in successful(payments):
        totals[p["shop"]] = totals.get(p["shop"], 0) + p["amount"]
    return totals


def top_shops(payments, n):
    """Return the n shops with the highest totals as (shop, total) pairs, highest first."""
    totals = total_by_shop(payments)
    return sorted(totals.items(), key=lambda pair: pair[1], reverse=True)[:n]
