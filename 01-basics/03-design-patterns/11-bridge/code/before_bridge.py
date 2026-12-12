class ReminderSms:
    def send(self, name: str) -> str:
        return f"SMS: {name}, return the car today"


class ReminderEmail:
    def send(self, name: str) -> str:
        return f"Email: {name}, return the car today"


class ReceiptSms:
    def send(self, name: str) -> str:
        return f"SMS: {name}, thank you for paying"


# a class for every pair, and nobody wrote ReceiptEmail
SENDERS = {
    ("reminder", "sms"): ReminderSms(),
    ("reminder", "email"): ReminderEmail(),
    ("receipt", "sms"): ReceiptSms(),
}


if __name__ == "__main__":
    for kind in ["reminder", "receipt"]:
        sender = SENDERS.get((kind, "email"))
        print(sender.send("Asha") if sender else f"no {kind} by email")
