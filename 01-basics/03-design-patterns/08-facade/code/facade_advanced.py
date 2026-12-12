"""
FACADE: GO DEEPER
=================
One simple front door for a group of classes.

Read after_facade.py first. This file answers the next questions.

Key concepts:
1. Pass the parts in - a facade that is easy to test
2. When a step fails - undo the steps that already worked
3. Not one big class - several small front doors

How to run:
    python facade_advanced.py
"""

from collections.abc import Callable
from typing import Protocol


# =============================================================================
# 1. PASS THE PARTS IN
# =============================================================================
"""
In after_facade.py the facade creates its own parts, which is short. If a part
is slow or outside your control, such as a payment, pass it in. A test can
then use a fake.

A small function can build the usual set, so that callers stay simple.
"""


class Payments(Protocol):
    def charge(self, amount: int) -> None: ...

    def give_back(self, amount: int) -> None: ...


class Keys(Protocol):
    def hand_over(self, car: str) -> None: ...


class PrintPayments:
    def charge(self, amount: int) -> None:
        print(f"charged {amount}")

    def give_back(self, amount: int) -> None:
        print(f"gave back {amount}")


class PrintKeys:
    def hand_over(self, car: str) -> None:
        print(f"keys of {car} handed over")


class PickupDesk:
    def __init__(self, payments: Payments, keys: Keys) -> None:
        self._payments = payments
        self._keys = keys

    def pick_up(self, car: str, amount: int) -> None:
        self._payments.charge(amount)
        self._keys.hand_over(car)


def usual_desk() -> PickupDesk:
    return PickupDesk(PrintPayments(), PrintKeys())


def demo_pass_parts_in() -> None:
    usual_desk().pick_up("Corolla", 1500)


# =============================================================================
# 2. WHEN A STEP FAILS
# =============================================================================
"""
If the keys are missing, the customer has already paid. The facade knows the
order of the steps, so it is the right place to undo them.

SafePickupDesk gives the money back and raises the error again. It catches
every error here because it does not hide it.

If giving the money back can fail as well, save the job and try again later.
"""


class LostKeys:
    def hand_over(self, car: str) -> None:
        raise LookupError(f"the keys of {car} are missing")


class SafePickupDesk(PickupDesk):
    def pick_up(self, car: str, amount: int) -> None:
        self._payments.charge(amount)
        try:
            self._keys.hand_over(car)
        except Exception:
            self._payments.give_back(amount)
            raise


def demo_failed_step() -> None:
    try:
        SafePickupDesk(PrintPayments(), LostKeys()).pick_up("Corolla", 1500)
    except LookupError as error:
        print(f"LookupError: {error}")


# =============================================================================
# 3. NOT ONE BIG CLASS
# =============================================================================
"""
A facade called RentalSystem, with forty methods, is the mess you wanted to
hide. Make one facade for each kind of caller.

In Python, a facade can also be a module with a few functions, or the
__init__.py of a package that shows only what others should use.
"""


class CustomerDesk:
    """What a customer can do."""

    def search(self, city: str) -> list[str]:
        return ["Corolla", "Defender"] if city == "Pune" else []


class WorkshopDesk:
    """What the workshop can do."""

    def __init__(self, now_due: Callable[[], list[str]]) -> None:
        self._now_due = now_due

    def service_list(self) -> str:
        return ", ".join(self._now_due()) or "nothing today"


def demo_small_facades() -> None:
    print(CustomerDesk().search("Pune"))
    print(WorkshopDesk(now_due=lambda: ["Corolla"]).service_list())


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Pass in the parts that are slow or outside your control.
2. The facade knows the order, so it also undoes failed steps.
3. Make one small facade per kind of caller.
4. A module with a few functions can be a facade.

SYNTAX TO REMEMBER
    class ReturnDesk:
        def return_car(self, car: Car) -> int: ...

    try: ...
    except Exception:
        undo()
        raise
"""


if __name__ == "__main__":
    demos = [
        ("1. Pass the parts in", demo_pass_parts_in),
        ("2. When a step fails", demo_failed_step),
        ("3. Not one big class", demo_small_facades),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
