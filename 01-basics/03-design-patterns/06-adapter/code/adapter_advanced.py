"""
ADAPTER: GO DEEPER
==================
Make two sides that do not fit work together.

Read after_adapter.py first. This file answers the next questions.

Key concepts:
1. Translate the errors too   - no library errors in the rest of the app
2. A function as an adapter   - enough when there is one method
3. Old data, new shape        - adapters also work for data
4. Adapter and its neighbours - four patterns that wrap an object

How to run:
    python adapter_advanced.py
"""

from collections.abc import Callable
from typing import Protocol


# =============================================================================
# 1. TRANSLATE THE ERRORS TOO
# =============================================================================
"""
An adapter translates names, units and results. It must also translate errors.
If the app catches CardPayError, it depends on the library again.

"raise ... from error" keeps the original error, so it still shows in the log.
"""


class PaymentFailed(Exception):
    """Our own error. The app knows only this one."""


class Payment(Protocol):
    def pay(self, rupees: int) -> str: ...


class CardPayError(Exception):
    """Pretend this comes from a library."""


class CardPay:
    """Pretend this comes from a library."""

    def charge_card(self, amount: str) -> int:
        if float(amount) > 50_000:
            raise CardPayError("E42")
        return 7


class CardPayAdapter:
    def __init__(self, library: CardPay) -> None:
        self._library = library

    def pay(self, rupees: int) -> str:
        try:
            number = self._library.charge_card(f"{rupees}.00")
        except CardPayError as error:
            raise PaymentFailed("the card was refused") from error
        return f"CARD-{number}"


def demo_errors() -> None:
    payment = CardPayAdapter(CardPay())
    print(payment.pay(1500))
    try:
        payment.pay(90_000)
    except PaymentFailed as error:
        print(f"PaymentFailed: {error}, caused by {error.__cause__!r}")


# =============================================================================
# 2. A FUNCTION AS AN ADAPTER
# =============================================================================
"""
If your code needs only one function, the adapter can be a function that
returns a function. No class is needed.
"""


Pay = Callable[[int], str]


def adapt_card_pay(library: CardPay) -> Pay:
    def pay(rupees: int) -> str:
        try:
            number = library.charge_card(f"{rupees}.00")
        except CardPayError as error:
            raise PaymentFailed("the card was refused") from error
        return f"CARD-{number}"

    return pay


def demo_function_adapter() -> None:
    pay = adapt_card_pay(CardPay())
    print(pay(1500))


# =============================================================================
# 3. OLD DATA, NEW SHAPE
# =============================================================================
"""
An old system sends each car as a dict with short keys. Translate it once, at
the edge of the app. The rest of the code never sees the old keys.

Here the adapter reads from the old system and keeps no copy, so it always
shows the latest value.
"""


class OldFleetSystem:
    def __init__(self) -> None:
        self.rows = {"KA01": {"mdl": "Corolla", "odo_m": 45_000_000}}


class FleetReader(Protocol):
    def km(self, plate: str) -> int: ...


class OldFleetAdapter:
    def __init__(self, old: OldFleetSystem) -> None:
        self._old = old

    def km(self, plate: str) -> int:
        return self._old.rows[plate]["odo_m"] // 1000  # metres to km


def service_is_due(fleet: FleetReader, plate: str) -> bool:
    return fleet.km(plate) >= 40_000


def demo_old_data() -> None:
    print(service_is_due(OldFleetAdapter(OldFleetSystem()), "KA01"))


# =============================================================================
# 4. ADAPTER AND ITS NEIGHBOURS
# =============================================================================
"""
    adapter      changes the interface, so that two sides fit
    decorator    keeps the interface, and adds behaviour
    proxy        keeps the interface, and controls access
    facade       gives a simpler interface to several objects

Ask two questions. Is the interface the same? Why is the object wrapped?

Below, the adapter changes pay_by_cash(note_count) into pay(rupees). The
logging wrapper keeps pay(rupees), so it is a decorator, and it fits around
any adapter.
"""


class CashBox:
    def pay_by_cash(self, notes_of_100: int) -> None:
        print(f"{notes_of_100} notes received")


class CashAdapter:
    def __init__(self, box: CashBox) -> None:
        self._box = box

    def pay(self, rupees: int) -> str:
        if rupees % 100:
            raise PaymentFailed("the cash box takes only notes of 100")
        self._box.pay_by_cash(rupees // 100)
        return "CASH"


class LoggedPayment:
    """Not an adapter: the same interface on both sides."""

    def __init__(self, payment: Payment) -> None:
        self._payment = payment

    def pay(self, rupees: int) -> str:
        print(f"paying {rupees}")
        return self._payment.pay(rupees)


def demo_neighbours() -> None:
    print(LoggedPayment(CashAdapter(CashBox())).pay(1500))


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Translate names, units, results and errors.
2. Use a function when only one method is needed.
3. Translate old data once, at the edge of the app.
4. An adapter changes the interface. A decorator and a proxy keep it.

SYNTAX TO REMEMBER
    class QuickPayAdapter:
        def __init__(self, quickpay: QuickPay) -> None: ...
        def pay(self, rupees: int) -> str: ...

    raise PaymentFailed("...") from error
"""


if __name__ == "__main__":
    demos = [
        ("1. Translate the errors too", demo_errors),
        ("2. A function as an adapter", demo_function_adapter),
        ("3. Old data, new shape", demo_old_data),
        ("4. Adapter and its neighbours", demo_neighbours),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
