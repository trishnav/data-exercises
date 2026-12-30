"""Sums that a small lender does every day. See README.md for the details."""


def share(part, whole):
    """Return part as a percentage of whole, 1 decimal. None if whole is 0."""
    if whole == 0:
        return None
    return round(100 * part / whole, 1)


def monthly_interest(principal, annual_rate=18):
    """Return one month of interest in rupees, 2 decimals."""
    return round(principal * annual_rate / 12 / 100, 2)


def emi(principal, annual_rate, months):
    """Return the monthly instalment in rupees, 2 decimals."""
    if annual_rate == 0:
        return round(principal / months, 2)
    r = annual_rate / 12 / 100
    return round(principal * r * (1 + r) ** months / ((1 + r) ** months - 1), 2)


def overdue_bucket(days_late):
    """Return "on time", "1 to 30", "31 to 60" or "over 60"."""
    if days_late <= 0:
        return "on time"
    if days_late <= 30:
        return "1 to 30"
    if days_late <= 60:
        return "31 to 60"
    return "over 60"


def summary(amounts):
    """Return three values: count, total and average."""
    if not amounts:
        return 0, 0, None
    return len(amounts), sum(amounts), round(sum(amounts) / len(amounts), 2)


# Your own test for share: (part, whole, expected answer), at least three of them.
SHARE_EXAMPLES = [
    (1, 2, 50.0),
    (1, 3, 33.3),
    (5, 0, None),
]


def approval_report(applications):
    """Return a dictionary: channel -> percentage of its applications approved."""
    total = {}
    approved = {}
    for a in applications:
        channel = a["channel"]
        total[channel] = total.get(channel, 0) + 1
        if a["status"] == "approved":
            approved[channel] = approved.get(channel, 0) + 1
    return {channel: share(approved.get(channel, 0), total[channel]) for channel in total}
