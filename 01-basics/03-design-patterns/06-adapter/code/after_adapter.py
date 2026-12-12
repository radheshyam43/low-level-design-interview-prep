from typing import Protocol


class QuickPay:
    """Pretend this is a library: we cannot change it."""

    def __init__(self) -> None:
        self.paise_received = 0

    def make_payment(self, paise: int) -> dict[str, str]:
        self.paise_received += paise
        return {"ref": "QP1", "charged": f"{paise / 100:.2f} rupees"}


class Payment(Protocol):
    def pay(self, rupees: int) -> str: ...


class QuickPayAdapter:
    def __init__(self, quickpay: QuickPay) -> None:
        self._quickpay = quickpay

    def pay(self, rupees: int) -> str:
        result = self._quickpay.make_payment(rupees * 100)
        return result["ref"]


def checkout(payment: Payment, rupees: int) -> str:
    return f"Paid, reference {payment.pay(rupees)}"


if __name__ == "__main__":
    quickpay = QuickPay()
    print(checkout(QuickPayAdapter(quickpay), 1500))
    print(quickpay.paise_received)
