"""Clean the values that people typed by hand. See README.md for the details."""


def clean_name(text):
    """Return the name without outer spaces, each word starting with a capital."""
    return text.strip().title()


def to_rupees(text):
    """Return an amount like "₹1,132.00" as a float."""
    return float(text.replace("₹", "").replace(",", "").strip())


def show_rupees(amount):
    """Return a number as text like "₹1,132.00"."""
    return f"₹{amount:,.2f}"


def clean_phone(text):
    """Return the last 10 digits as text, or None if there are not exactly 10."""
    phone = text.replace(" ", "").replace("-", "")[-10:]
    if len(phone) == 10 and phone.isdigit():
        return phone
    return None


def score_band(score):
    """Return "good", "fair", "weak" or "no score"."""
    if score is None:
        return "no score"
    if score >= 750:
        return "good"
    if score >= 650:
        return "fair"
    return "weak"


def reminder(name, amount, days_late):
    """Return the reminder message for one customer."""
    name = clean_name(name)
    if days_late <= 0:
        return f"{name}: nothing is due."
    if days_late == 1:
        return f"{name}: {show_rupees(amount)} is 1 day late."
    return f"{name}: {show_rupees(amount)} is {days_late} days late."
