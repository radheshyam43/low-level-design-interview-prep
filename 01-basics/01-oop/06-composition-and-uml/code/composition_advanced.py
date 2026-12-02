"""
COMPOSITION: GO DEEPER
======================
Composition = build an object from smaller objects ("has a").

Read after_composition.py and relationships.py first.

Key concepts:
1. Class explosion       - why inheritance multiplies and composition adds
2. Delegation            - ask your part to do the work
3. Dependency injection  - receive parts instead of creating them
4. Ownership             - who creates a part, and who may change it
5. Snapshot              - keep a copy of what was true at that time
6. Tree of parts         - treat one item and a group in the same way

How to run:
    python composition_advanced.py
"""

from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime


# =============================================================================
# 1. CLASS EXPLOSION
# =============================================================================
"""
A rental car can be delivered to your door or picked up at a branch, with or
without full insurance, with or without a driver.

    Inheritance:  2 x 2 x 2 = 8 classes (InsuredDoorDeliveryDriverRental, ...)
    Composition:  2 + 2 + 2 = 6 small choices, combined freely

Each new option doubles the first number and adds little to the second.
Two of the three choices are shown below.
"""


class DoorDelivery:
    def fee(self) -> int:
        return 500


class BranchPickup:
    def fee(self) -> int:
        return 0


class FullInsurance:
    def fee(self) -> int:
        return 300


class NoInsurance:
    def fee(self) -> int:
        return 0


class Rental:
    """One class. Its parts decide the behaviour."""

    def __init__(
        self, rent: int, handover: DoorDelivery | BranchPickup, insurance: FullInsurance | NoInsurance
    ) -> None:
        self._rent = rent
        self._handover = handover
        self._insurance = insurance

    def total(self) -> int:
        return self._rent + self._handover.fee() + self._insurance.fee()


def demo_class_explosion() -> None:
    print(Rental(4000, DoorDelivery(), FullInsurance()).total())
    print(Rental(4000, BranchPickup(), NoInsurance()).total())


# =============================================================================
# 2. DELEGATION
# =============================================================================
"""
Delegation = an object passes the work to its part.

Compare:
    trip.car.engine.km_per_percent * percent_full - distance    the caller knows three classes
    trip.km_left(percent_full)                                  the caller knows one

This is the Law of Demeter: talk to your direct parts, not to their parts.
"""


@dataclass(frozen=True)
class Engine:
    kind: str
    km_per_percent: int

    def range_for(self, percent_full: int) -> int:
        return percent_full * self.km_per_percent


class Car:
    def __init__(self, engine: Engine) -> None:
        self._engine = engine

    def range_km(self, percent_full: int) -> int:
        return self._engine.range_for(percent_full)


class RoadTrip:
    def __init__(self, car: Car, distance_km: int) -> None:
        self._car = car
        self._distance_km = distance_km

    def km_left(self, percent_full: int) -> int:
        return self._car.range_km(percent_full) - self._distance_km


def demo_delegation() -> None:
    print(RoadTrip(Car(Engine("petrol", 6)), distance_km=150).km_left(40))  # 240 - 150


# =============================================================================
# 3. DEPENDENCY INJECTION
# =============================================================================
"""
If Branch called datetime.now() inside is_open(), a test would pass in the day
and fail at night. Instead, we give the clock to the object. This is
dependency injection: receive what you need, do not create it inside.

A default keeps normal use simple.
"""


class Branch:
    def __init__(self, opens: int, closes: int, now: Callable[[], datetime] = datetime.now) -> None:
        self._opens = opens
        self._closes = closes
        self._now = now  # a function we can replace in tests

    def is_open(self) -> bool:
        return self._opens <= self._now().hour < self._closes


def demo_injection() -> None:
    noon, midnight = datetime(2026, 1, 1, 12), datetime(2026, 1, 1, 0)
    print(Branch(9, 22, now=lambda: noon).is_open())
    print(Branch(9, 22, now=lambda: midnight).is_open())


# =============================================================================
# 4. OWNERSHIP
# =============================================================================
"""
    Composition    the whole creates and owns the part
    Aggregation    the part comes from outside and is shared

A workshop shares mechanics with other workshops, but owns its job list.
Python will not enforce this. You show ownership by creating parts inside
and never giving out the real collection.
"""


class Mechanic:
    def __init__(self, name: str) -> None:
        self.name = name


class Workshop:
    def __init__(self, mechanics: list[Mechanic]) -> None:
        self._mechanics = list(mechanics)  # aggregation: our own list, shared mechanics
        self._jobs: list[str] = []  # composition: created and owned here

    def add_job(self, car: str) -> None:
        self._jobs.append(car)

    @property
    def jobs(self) -> tuple[str, ...]:
        return tuple(self._jobs)

    @property
    def mechanics(self) -> tuple[Mechanic, ...]:
        return tuple(self._mechanics)


def demo_ownership() -> None:
    team = [Mechanic("Meera")]
    first, second = Workshop(team), Workshop(team)
    team.clear()  # changes the caller's list only
    print(len(first.mechanics), first.mechanics[0] is second.mechanics[0])  # the mechanic is shared
    first.add_job("Corolla")
    print(first.jobs, second.jobs)  # jobs are not


# =============================================================================
# 5. SNAPSHOT
# =============================================================================
"""
If a booking points to the car's current rate, raising the rate next month
changes old bookings. A booking must copy the values at the time it is made.

Frozen dataclasses make good snapshots, because they cannot change later.
"""


class CarRate:
    def __init__(self, model: str, daily_rate: int) -> None:
        self.model = model
        self.daily_rate = daily_rate


@dataclass(frozen=True)
class BookingLine:
    model: str
    daily_rate: int
    days: int

    @classmethod
    def from_rate(cls, rate: CarRate, days: int) -> "BookingLine":
        return cls(rate.model, rate.daily_rate, days)

    def total(self) -> int:
        return self.daily_rate * self.days


def demo_snapshot() -> None:
    corolla = CarRate("Corolla", 1000)
    line = BookingLine.from_rate(corolla, 2)
    corolla.daily_rate = 1200
    print(line.total())  # still 2000


# =============================================================================
# 6. TREE OF PARTS
# =============================================================================
"""
A service kit holds parts, and even other kits. If a part and a kit have the
same price() method, callers need not know which one they have.
This is the Composite pattern.
"""


class Part:
    def __init__(self, price: int) -> None:
        self._price = price

    def price(self) -> int:
        return self._price


class Kit:
    def __init__(self, parts: list["Part | Kit"], discount: int = 0) -> None:
        self._parts = list(parts)
        self._discount = discount

    def price(self) -> int:
        return max(sum(part.price() for part in self._parts) - self._discount, 0)


def demo_tree() -> None:
    oil_change = Kit([Part(800), Part(300)], discount=100)  # oil and filter
    full_service = Kit([oil_change, oil_change, Part(500)])
    print(oil_change.price(), full_service.price())


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Inheritance multiplies classes; composition adds parts.
2. Delegate: ask your part, and do not reach through it.
3. Receive clocks, databases and services from outside.
4. Create what you own inside; share what you do not own.
5. Copy values that must not change later.
6. Give one item and a group the same method.

SYNTAX TO REMEMBER
    def __init__(self, now=datetime.now): self._now = now
    return tuple(self._parts)
"""


if __name__ == "__main__":
    demos = [
        ("1. Class explosion", demo_class_explosion),
        ("2. Delegation", demo_delegation),
        ("3. Dependency injection", demo_injection),
        ("4. Ownership", demo_ownership),
        ("5. Snapshot", demo_snapshot),
        ("6. Tree of parts", demo_tree),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
