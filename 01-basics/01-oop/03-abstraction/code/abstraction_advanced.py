"""
ABSTRACTION: GO DEEPER
======================
Abstraction = show what something does, and hide how it does it.

Read after_abstraction.py first. This file answers the questions that come next.

Key concepts:
1. Template method      - fixed steps in the parent, details in the children
2. Abstract properties  - children must provide a value
3. Small interfaces     - do not promise what a class cannot do
4. ABC or Protocol      - two ways to describe a contract
5. Own error types      - stop hidden details from leaking out
6. Wrapper              - add retries without changing the payment class

How to run:
    python abstraction_advanced.py
"""

from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable


# =============================================================================
# 1 and 2. TEMPLATE METHOD AND ABSTRACT PROPERTIES
# =============================================================================
"""
An abstract class can also have normal methods. A common use is the
template method: the parent fixes the order of the steps, and the children
fill in some of them.

A property can be abstract too. Put @property above @abstractmethod.
"""


class Engine(ABC):
    """Every engine starts with the same steps: safety rule, check, ignite."""

    @property
    @abstractmethod
    def label(self) -> str:
        """Name shown on the dashboard."""

    def start(self, brake_pressed: bool) -> str:
        """Template method: children should not override this."""
        if not brake_pressed:
            raise ValueError("Press the brake to start")  # one shared rule
        self._check()
        note = self._ignite()
        return f"{self.label} started ({note})"

    def _check(self) -> None:
        """Optional step (a hook). By default there is nothing to check."""

    @abstractmethod
    def _ignite(self) -> str:
        """Required step: get the engine running and return a short note."""


class DieselEngine(Engine):
    label = "Diesel"  # a plain class attribute also satisfies an abstract property

    def _ignite(self) -> str:
        return "glow plugs warmed"


class ElectricMotor(Engine):
    def __init__(self, battery_percent: int) -> None:
        self._battery_percent = battery_percent

    @property
    def label(self) -> str:
        return f"Electric {self._battery_percent}%"

    def _check(self) -> None:
        if not 0 <= self._battery_percent <= 100:
            raise ValueError("Invalid battery level")
        if self._battery_percent < 5:
            raise ValueError("Battery too low")

    def _ignite(self) -> str:
        return "silent"


class NoLabel(Engine):
    """Incomplete: label is missing, so it cannot be created."""

    def _ignite(self) -> str:
        return "X"


def demo_template_method() -> None:
    print(DieselEngine().start(brake_pressed=True))
    print(ElectricMotor(80).start(brake_pressed=True))
    try:
        NoLabel()
    except TypeError:
        print("TypeError: label is missing")


# =============================================================================
# 3. SMALL INTERFACES
# =============================================================================
"""
A diesel engine cannot be plugged in. If charge() was in Engine, DieselEngine
would have to raise an error, and callers would find out too late.

Put charge() in its own small interface. A class picks what it supports.
This is the interface segregation principle.
"""


class Chargeable(ABC):
    @abstractmethod
    def charge(self, hours: int) -> str: ...


class PlugInHybrid(Engine, Chargeable):
    """Supports both contracts."""

    label = "Plug-in hybrid"

    def _ignite(self) -> str:
        return "battery first"

    def charge(self, hours: int) -> str:
        return f"Charged for {hours} hours"


def park_overnight(engine: Engine) -> str:
    if isinstance(engine, Chargeable):  # asks "can you do this?", not "which type?"
        return engine.charge(8)
    return "Parked, no charging"


def demo_small_interfaces() -> None:
    print(park_overnight(PlugInHybrid()))
    print(park_overnight(DieselEngine()))


# =============================================================================
# 4. ABC OR PROTOCOL
# =============================================================================
"""
    ABC        the class says "I am an Engine" by inheriting
               missing methods fail when an object is created

    Protocol   any class with the right methods fits, with no inheritance
               checked by tools such as mypy, not by Python itself

Use Protocol for classes you cannot change, such as those in a library.

@runtime_checkable allows isinstance, but it only checks that the method
exists. It does not check its parameters or return type.
"""


@runtime_checkable
class CanTrack(Protocol):
    def track(self, car_id: int) -> str: ...


class LibraryTracker:
    """Pretend this GPS tracker comes from a library. It inherits from nothing of ours."""

    def track(self, car_id: int) -> str:
        return f"Car {car_id} is 2 km away"


class BadTracker:
    """Has track(), but with the wrong parameters."""

    def track(self) -> int:
        return 0


def demo_protocol() -> None:
    tracker: CanTrack = LibraryTracker()
    print(tracker.track(7))
    print(isinstance(BadTracker(), CanTrack))  # True: only the name is checked


# =============================================================================
# 5. OWN ERROR TYPES
# =============================================================================
"""
The rental app takes a payment for every booking.

If the booking code must catch a bank library's TimeoutError, it knows which
library is inside. That is a leaky abstraction: change the library, and the
booking code breaks.

Convert the inside error to your own. "raise ... from error" keeps the
original for debugging.
"""


class PaymentError(Exception):
    """Base for all payment problems."""


class TemporaryPaymentError(PaymentError):
    """Trying again may work."""


class Bank:
    """A pretend bank. It takes the money, but its first answers get lost."""

    def __init__(self, failures: int = 0) -> None:
        self.failures = failures
        self.total_charged = 0
        self._seen: set[str] = set()  # request keys already charged

    def charge(self, key: str, amount: int) -> None:
        if key not in self._seen:  # same key again: not charged twice
            self._seen.add(key)
            self.total_charged += amount
        if self.failures > 0:
            self.failures -= 1
            raise TimeoutError("bank did not answer")  # the money is already taken


class Payer(Protocol):
    """The contract for sections 5 and 6: a payment with a request key."""

    def pay(self, key: str, amount: int) -> str: ...


class NetBanking:
    def __init__(self, bank: Bank) -> None:
        self._bank = bank

    def pay(self, key: str, amount: int) -> str:
        try:
            self._bank.charge(key, amount)
        except TimeoutError as error:
            raise TemporaryPaymentError("Please try again") from error
        return f"Paid {amount}"


def demo_own_errors() -> None:
    try:
        NetBanking(Bank(failures=1)).pay("booking-1", 4500)
    except PaymentError as error:
        print(f"{type(error).__name__}: {error}")
        print(f"caused by: {error.__cause__!r}")


# =============================================================================
# 6. WRAPPER: RETRIES WITHOUT CHANGING ANYTHING
# =============================================================================
"""
RetryPayment has the same pay() method, so the booking code cannot tell the difference.
It holds another payment and tries again on temporary errors.
This is the Decorator pattern.

Danger: after a timeout we do not know if the bank charged the customer.
Every try must send the same key (an idempotency key), so the bank can
recognise a repeat and not charge twice.
"""


class RetryPayment:
    def __init__(self, inner: Payer, tries: int = 3) -> None:
        if tries < 1:
            raise ValueError("tries must be at least 1")
        self._inner = inner
        self._tries = tries

    def pay(self, key: str, amount: int) -> str:
        for attempt in range(1, self._tries + 1):
            try:
                return self._inner.pay(key, amount)  # same key on every try
            except TemporaryPaymentError:
                if attempt == self._tries:
                    raise  # give up and let the caller decide
        raise AssertionError("unreachable")


def demo_wrapper() -> None:
    bank = Bank(failures=2)
    payment = RetryPayment(NetBanking(bank))
    print(payment.pay("booking-1", 4500))  # works on the third try
    print(bank.total_charged)  # 4500: three tries, charged once


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. A template method fixes the steps; children fill in the details.
2. Properties can be abstract too.
3. Split big interfaces, so no class promises what it cannot do.
4. ABC: inherit and be checked at creation. Protocol: just match the shape.
5. Convert inside errors into your own error types.
6. A wrapper with the same method can add behaviour from outside.

SYNTAX TO REMEMBER
    @property
    @abstractmethod
    def label(self) -> str: ...

    raise TemporaryPaymentError("...") from error
"""


if __name__ == "__main__":
    demos = [
        ("1 and 2. Template method, abstract property", demo_template_method),
        ("3. Small interfaces", demo_small_interfaces),
        ("4. ABC or Protocol", demo_protocol),
        ("5. Own error types", demo_own_errors),
        ("6. Retry wrapper", demo_wrapper),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
