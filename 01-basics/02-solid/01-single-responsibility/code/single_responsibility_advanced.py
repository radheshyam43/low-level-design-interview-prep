"""
SINGLE RESPONSIBILITY: GO DEEPER
================================
A class should have one reason to change.

Read after_single_responsibility.py first. This file answers the questions that come next.

Key concepts:
1. Who asks for the change? - a shared helper can serve two different people
2. Saving is its own job    - a repository keeps storage out of the rental
3. A class that coordinates - it runs the steps, and does none of them itself
4. Functions too            - keep calculating apart from reading and printing
5. When not to split        - several methods can still be one job

How to run:
    python single_responsibility_advanced.py
"""

from collections.abc import Callable
from dataclasses import dataclass
from math import ceil
from typing import Protocol


# =============================================================================
# 1. WHO ASKS FOR THE CHANGE?
# =============================================================================
"""
"One reason to change" means one person or team whose needs shape the code.

Here, two teams need the length of a trip:
    billing     a started day counts as a full day
    workshop    the real hours, to plan the next service

If both use one shared days() helper, a new billing rule also changes the
service plan. The two rules look alike, but they change for different reasons.
"""


@dataclass(frozen=True)
class Trip:
    hours: int


class Billing:
    def days_to_charge(self, trip: Trip) -> int:
        return ceil(trip.hours / 24)


class Workshop:
    def days_used(self, trip: Trip) -> float:
        return trip.hours / 24


def demo_who_asks() -> None:
    trip = Trip(hours=30)
    print(Billing().days_to_charge(trip))  # 2: the second day has started
    print(Workshop().days_used(trip))  # 1.25: the real use


# =============================================================================
# 2. SAVING IS ITS OWN JOB
# =============================================================================
"""
A rental with a save() method must change when the database changes.

A repository is a class that only stores and finds objects. The rental does
not know that it is being saved.
"""


@dataclass(frozen=True)
class Rental:
    id: int
    phone: str
    days: int
    rate: int

    def cost(self) -> int:
        return self.days * self.rate


class RentalRepository(Protocol):
    def add(self, rental: Rental) -> None: ...

    def get(self, rental_id: int) -> Rental: ...


class MemoryRentalRepository:
    """Keeps rentals in a dict. A database version would have the same methods."""

    def __init__(self) -> None:
        self._rentals: dict[int, Rental] = {}

    def add(self, rental: Rental) -> None:
        if rental.id in self._rentals:
            raise ValueError(f"Rental {rental.id} already exists")
        self._rentals[rental.id] = rental

    def get(self, rental_id: int) -> Rental:
        if rental_id not in self._rentals:
            raise LookupError(f"No rental {rental_id}")
        return self._rentals[rental_id]


def demo_repository() -> None:
    rentals = MemoryRentalRepository()
    rentals.add(Rental(1, "9000000001", days=2, rate=500))
    print(rentals.get(1).cost())
    try:
        rentals.get(7)
    except LookupError as error:
        print(f"LookupError: {error}")


# =============================================================================
# 3. A CLASS THAT COORDINATES
# =============================================================================
"""
After a split, something must still run the steps in order. Give that job to
one small class.

It uses several classes, but it has one reason to change: the order of the
steps. If it starts to calculate prices or format text, it has taken on a
second job.
"""


class Sender(Protocol):
    def send(self, phone: str, text: str) -> None: ...


class PrintSender:
    def send(self, phone: str, text: str) -> None:
        print(f"SMS to {phone}: {text}")


def short_invoice(rental: Rental) -> str:
    return f"Rental {rental.id}, total {rental.cost()}"


class RentalDesk:
    def __init__(
        self,
        rentals: RentalRepository,
        to_text: Callable[[Rental], str],
        sender: Sender,
    ) -> None:
        self._rentals = rentals
        self._to_text = to_text
        self._sender = sender

    def confirm(self, rental: Rental) -> None:
        # save first: if saving fails, the customer gets no message
        self._rentals.add(rental)
        self._sender.send(rental.phone, self._to_text(rental))


def demo_coordinator() -> None:
    desk = RentalDesk(MemoryRentalRepository(), short_invoice, PrintSender())
    rental = Rental(1, "9000000001", days=2, rate=500)
    desk.confirm(rental)
    try:
        desk.confirm(rental)
    except ValueError as error:
        print(f"ValueError: {error}")  # and no second message


# =============================================================================
# 4. FUNCTIONS TOO
# =============================================================================
"""
A function that reads text, calculates and prints has three jobs, and it is
hard to test without catching its output.

Split it: parse_days reads, late_fee calculates, and only the demo prints.
"""


def parse_days(text: str) -> int:
    days = int(text)
    if days < 0:
        raise ValueError("days cannot be negative")
    return days


def late_fee(days_late: int, rate: int) -> int:
    """Each late day costs one and a half times the normal rate."""
    return days_late * rate * 3 // 2


def demo_functions() -> None:
    print(late_fee(parse_days("2"), rate=500))


# =============================================================================
# 5. WHEN NOT TO SPLIT
# =============================================================================
"""
One job does not mean one method.

PriceRules has three methods, and all of them change for the same reason: the
company changes its prices. Splitting it into RentRule, TaxRule and TotalRule
would spread one change over three classes.

Cohesion = how closely the parts of a class belong together. Split when the
parts change for different reasons. Keep them together when they change together.
"""


@dataclass(frozen=True)
class PriceRules:
    rate: int
    tax_percent: int

    def rent(self, days: int) -> int:
        return days * self.rate

    def tax(self, days: int) -> int:
        return self.rent(days) * self.tax_percent // 100

    def total(self, days: int) -> int:
        return self.rent(days) + self.tax(days)


def demo_when_not_to_split() -> None:
    prices = PriceRules(rate=500, tax_percent=5)
    print(prices.rent(2), prices.tax(2), prices.total(2))


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Ask who would request the change. Two answers mean two jobs.
2. Keep storage in a repository, not in the object being stored.
3. Let one small class run the steps, and do none of the work itself.
4. Keep calculating apart from reading and printing.
5. Do not split code that changes together.

SYNTAX TO REMEMBER
    class RentalRepository(Protocol): ...

    class RentalDesk:
        def __init__(self, rentals, to_text, sender): ...
"""


if __name__ == "__main__":
    demos = [
        ("1. Who asks for the change?", demo_who_asks),
        ("2. Saving is its own job", demo_repository),
        ("3. A class that coordinates", demo_coordinator),
        ("4. Functions too", demo_functions),
        ("5. When not to split", demo_when_not_to_split),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
