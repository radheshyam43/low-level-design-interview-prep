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
An order can be delivered or picked up, now or later, for yourself or as a gift.

    Inheritance:  2 x 2 x 2 = 8 classes (GiftScheduledDeliveryOrder, ...)
    Composition:  2 + 2 + 2 = 6 small choices, combined freely

Each new option doubles the first number and adds little to the second.
"""


class Delivery:
    def fee(self) -> int:
        return 40


class Pickup:
    def fee(self) -> int:
        return 0


class GiftWrap:
    def fee(self) -> int:
        return 25


class NoWrap:
    def fee(self) -> int:
        return 0


class Order:
    """One class. Its parts decide the behaviour."""

    def __init__(self, subtotal: int, mode: Delivery | Pickup, wrap: GiftWrap | NoWrap) -> None:
        self._subtotal = subtotal
        self._mode = mode
        self._wrap = wrap

    def total(self) -> int:
        return self._subtotal + self._mode.fee() + self._wrap.fee()


def demo_class_explosion() -> None:
    print(Order(200, Delivery(), GiftWrap()).total())
    print(Order(200, Pickup(), NoWrap()).total())


# =============================================================================
# 2. DELEGATION
# =============================================================================
"""
Delegation = an object passes the work to its part.

Compare:
    app.partner.vehicle.minutes_per_km * km    the caller knows three classes
    app.arrival_time(km)                       the caller knows one

This is the Law of Demeter: talk to your direct parts, not to their parts.
"""


@dataclass(frozen=True)
class Vehicle:
    name: str
    minutes_per_km: int

    def time_for(self, km: int) -> int:
        return km * self.minutes_per_km


class Partner:
    def __init__(self, vehicle: Vehicle) -> None:
        self._vehicle = vehicle

    def delivery_time(self, km: int) -> int:
        return self._vehicle.time_for(km)


class Trip:
    def __init__(self, partner: Partner, cooking_minutes: int) -> None:
        self._partner = partner
        self._cooking_minutes = cooking_minutes

    def arrival_time(self, km: int) -> int:
        return self._cooking_minutes + self._partner.delivery_time(km)


def demo_delegation() -> None:
    print(Trip(Partner(Vehicle("cycle", 6)), cooking_minutes=15).arrival_time(4))


# =============================================================================
# 3. DEPENDENCY INJECTION
# =============================================================================
"""
If Shop called datetime.now() inside is_open(), a test would pass in the day
and fail at night. Instead, we give the clock to the object. This is
dependency injection: receive what you need, do not create it inside.

A default keeps normal use simple.
"""


class Shop:
    def __init__(self, opens: int, closes: int, now: Callable[[], datetime] = datetime.now) -> None:
        self._opens = opens
        self._closes = closes
        self._now = now  # a function we can replace in tests

    def is_open(self) -> bool:
        return self._opens <= self._now().hour < self._closes


def demo_injection() -> None:
    noon, midnight = datetime(2026, 1, 1, 12), datetime(2026, 1, 1, 0)
    print(Shop(9, 22, now=lambda: noon).is_open())
    print(Shop(9, 22, now=lambda: midnight).is_open())


# =============================================================================
# 4. OWNERSHIP
# =============================================================================
"""
    Composition    the whole creates and owns the part
    Aggregation    the part comes from outside and is shared

Python will not enforce this. You show ownership by creating parts inside
and never giving out the real collection.
"""


class Cook:
    def __init__(self, name: str) -> None:
        self.name = name


class Kitchen:
    def __init__(self, cooks: list[Cook]) -> None:
        self._cooks = list(cooks)  # aggregation: our own list, shared cooks
        self._tickets: list[str] = []  # composition: created and owned here

    def add_ticket(self, dish: str) -> None:
        self._tickets.append(dish)

    @property
    def tickets(self) -> tuple[str, ...]:
        return tuple(self._tickets)

    @property
    def cooks(self) -> tuple[Cook, ...]:
        return tuple(self._cooks)


def demo_ownership() -> None:
    team = [Cook("Meera")]
    first, second = Kitchen(team), Kitchen(team)
    team.clear()  # changes the caller's list only
    print(len(first.cooks), first.cooks[0] is second.cooks[0])  # the cook is shared
    first.add_ticket("Dosa")
    print(first.tickets, second.tickets)  # tickets are not


# =============================================================================
# 5. SNAPSHOT
# =============================================================================
"""
If a bill points to the menu's dish, raising the price next month changes
old bills. A bill must copy the values at the time of the order.

Frozen dataclasses make good snapshots, because they cannot change later.
"""


class MenuDish:
    def __init__(self, name: str, price: int) -> None:
        self.name = name
        self.price = price


@dataclass(frozen=True)
class BillLine:
    name: str
    unit_price: int
    quantity: int

    @classmethod
    def from_dish(cls, dish: MenuDish, quantity: int) -> "BillLine":
        return cls(dish.name, dish.price, quantity)

    def total(self) -> int:
        return self.unit_price * self.quantity


def demo_snapshot() -> None:
    dosa = MenuDish("Dosa", 80)
    line = BillLine.from_dish(dosa, 2)
    dosa.price = 100
    print(line.total())  # still 160


# =============================================================================
# 6. TREE OF PARTS
# =============================================================================
"""
A combo holds dishes, and even other combos. If a dish and a combo have the
same price() method, callers need not know which one they have.
This is the Composite pattern.
"""


class Dish:
    def __init__(self, price: int) -> None:
        self._price = price

    def price(self) -> int:
        return self._price


class Combo:
    def __init__(self, parts: list["Dish | Combo"], discount: int = 0) -> None:
        self._parts = list(parts)
        self._discount = discount

    def price(self) -> int:
        return max(sum(part.price() for part in self._parts) - self._discount, 0)


def demo_tree() -> None:
    breakfast = Combo([Dish(80), Dish(30)], discount=10)
    family = Combo([breakfast, breakfast, Dish(50)])
    print(breakfast.price(), family.price())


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
