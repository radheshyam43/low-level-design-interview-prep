from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: int) -> str:
        """Pay the amount and return a message. Raise ValueError if it fails."""


class UpiPayment(PaymentMethod):
    def __init__(self, upi_id: str) -> None:
        self._upi_id = upi_id

    def pay(self, amount: int) -> str:
        self._check_id()
        return f"Paid {amount} from {self._upi_id}"

    def _check_id(self) -> None:
        if "@" not in self._upi_id:
            raise ValueError("Invalid UPI ID")


class CardPayment(PaymentMethod):
    def __init__(self, number: str) -> None:
        self._number = number

    def pay(self, amount: int) -> str:
        self._check_number()
        return f"Paid {amount} from card ending {self._last_four()}"

    def _check_number(self) -> None:
        number = self._number
        if not (number.isascii() and number.isdigit() and len(number) == 16):
            raise ValueError("Invalid card number")

    def _last_four(self) -> str:
        return self._number[-4:]


# checkout is the entry point, so the shared amount rule lives here once.
# abstraction_advanced.py moves it into the parent class instead.
def checkout(amount: int, method: PaymentMethod) -> str:
    if amount <= 0:
        raise ValueError("Amount must be positive")
    return method.pay(amount)


if __name__ == "__main__":
    print(checkout(110, UpiPayment("asha@bank")))
    print(checkout(110, CardPayment("0000000000001234")))
    try:
        PaymentMethod()
    except TypeError:
        print("Cannot create PaymentMethod directly")
