from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        """Pay the amount and return a message."""


class UpiPayment(PaymentMethod):
    def pay(self, amount):
        return f"Paid {amount} using UPI"


class CardPayment(PaymentMethod):
    def pay(self, amount):
        return f"Paid {amount} using card"


def checkout(amount, method):
    return method.pay(amount)


if __name__ == "__main__":
    print(checkout(110, UpiPayment()))
    print(checkout(110, CardPayment()))
    try:
        PaymentMethod()
    except TypeError:
        print("Cannot create PaymentMethod directly")
