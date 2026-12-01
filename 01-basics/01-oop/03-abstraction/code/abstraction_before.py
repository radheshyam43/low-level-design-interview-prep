def checkout(amount, method):
    if method == "upi":
        return f"Paid {amount} using UPI"
    elif method == "card":
        return f"Paid {amount} using card"
    # every new payment method adds one more branch here


if __name__ == "__main__":
    print(checkout(110, "upi"))
    print(checkout(110, "cash"))
