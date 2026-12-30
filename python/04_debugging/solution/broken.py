"""Six functions, six bugs fixed. See README.md for what each function should do."""


def total_due(instalments):
    """Return the sum of a list of numbers."""
    total = 0
    for amount in instalments:
        total = total + amount
    return total


def loan_line(loan_id, principal):
    """Return text like "Loan 18: ₹79000"."""
    return f"Loan {loan_id}: ₹{principal}"


def customer_city(customer):
    """Return the city of one customer."""
    return customer["city"]


def average_amount(texts):
    """Return the average of amounts written as text. Leave empty texts out."""
    amounts = []
    for text in texts:
        if text:
            amounts.append(float(text.replace(",", "")))
    return sum(amounts) / len(amounts)


def count_late(days_late):
    """Return how many numbers in the list are above 0."""
    count = 0
    for days in days_late:
        if days > 0:
            count = count + 1
    return count


def worst_branch(late_share):
    """Return the name of the branch with the highest percentage."""
    worst = None
    highest = 0
    for branch, share in late_share.items():
        if share > highest:
            worst = branch
            highest = share
    return worst


# This part runs only when you run this file yourself, not in the tests.
if __name__ == "__main__":
    print(total_due([4910, 4910, 2000]), "should be 11820")
    print(loan_line(18, 79000), "should be Loan 18: ₹79000")
    print(customer_city({"full_name": "Hiren Roy", "city": "Guwahati"}), "should be Guwahati")
    print(average_amount(["239", "1,132.00", ""]), "should be 685.5")
    print(count_late([0, 12, 3]), "should be 2")
    print(worst_branch({"Jorhat": 21.5, "Tezpur": 30.2, "Silchar": 18.9}), "should be Tezpur")
