"""Write the receipt for a payment."""


def receipt(name, amount):
    """Return the text of the receipt."""
    return f"Received ₹{amount} from {name}"


if __name__ == "__main__":
    print(receipt("Hiren Roy", 4910))
