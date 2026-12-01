def checkout(amount: int, method: str, detail: str) -> str:
    # checkout knows the inside steps of every payment method
    if method == "upi":
        if "@" not in detail:
            raise ValueError("Invalid UPI ID")
        return f"Paid {amount} from {detail}"
    if method == "card":
        if len(detail) != 16:
            raise ValueError("Invalid card number")
        return f"Paid {amount} from card ending {detail[-4:]}"
    return "Unknown method"  # easy for the caller to miss


if __name__ == "__main__":
    print(checkout(110, "upi", "asha@bank"))
    print(checkout(110, "cash", ""))
