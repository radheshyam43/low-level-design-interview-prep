"""
PROXY: GO DEEPER
================
A stand-in with the same interface, which controls access to the real object.

Read after_proxy.py first. This file answers the next questions.

Key concepts:
1. A proxy that checks permission - who may call the real object
2. A proxy that remembers         - fewer calls to a slow service
3. Lazy work in Python            - cached_property is often enough
4. Passing everything on          - __getattr__ for classes with many methods

How to run:
    python proxy_advanced.py
"""

from collections.abc import Callable
from dataclasses import dataclass
from functools import cached_property
from typing import Protocol


# =============================================================================
# 1. A PROXY THAT CHECKS PERMISSION
# =============================================================================
"""
GuardedFleet has the same methods as Fleet. It checks the role, and then passes
the call on. Fleet itself has no permission rules, so they stay in one place.

It only protects if callers never receive the real Fleet.
"""


class FleetLike(Protocol):
    def cars(self) -> tuple[str, ...]: ...

    def sell(self, car: str) -> None: ...


class Fleet:
    def __init__(self, cars: list[str]) -> None:
        self._cars = list(cars)

    def cars(self) -> tuple[str, ...]:
        return tuple(self._cars)

    def sell(self, car: str) -> None:
        self._cars.remove(car)


@dataclass(frozen=True)
class Staff:
    name: str
    is_manager: bool = False


class GuardedFleet:
    def __init__(self, fleet: FleetLike, staff: Staff) -> None:
        self._fleet = fleet
        self._staff = staff

    def cars(self) -> tuple[str, ...]:
        return self._fleet.cars()  # everyone may look

    def sell(self, car: str) -> None:
        if not self._staff.is_manager:
            raise PermissionError(f"{self._staff.name} may not sell cars")
        self._fleet.sell(car)


def demo_permission() -> None:
    fleet = Fleet(["Corolla", "Defender"])
    try:
        GuardedFleet(fleet, Staff("Ravi")).sell("Corolla")
    except PermissionError as error:
        print(f"PermissionError: {error}")
    GuardedFleet(fleet, Staff("Asha", is_manager=True)).sell("Corolla")
    print(fleet.cars())


# =============================================================================
# 2. A PROXY THAT REMEMBERS
# =============================================================================
"""
FuelPrices asks a website, which is slow. The proxy keeps each answer for a
while. An old answer may be wrong, so the time limit is a business decision.

The clock is passed in, so that a test does not have to wait.
"""


class Prices(Protocol):
    def today(self, city: str) -> int: ...


class FuelPrices:
    def __init__(self) -> None:
        self.calls = 0

    def today(self, city: str) -> int:
        self.calls += 1
        return 100


class RememberedPrices:
    def __init__(self, prices: Prices, seconds: float, now: Callable[[], float]) -> None:
        self._prices = prices
        self._seconds = seconds
        self._now = now
        self._saved: dict[str, tuple[float, int]] = {}  # city: (time, price)

    def today(self, city: str) -> int:
        saved = self._saved.get(city)
        if saved is not None and self._now() - saved[0] < self._seconds:
            return saved[1]
        price = self._prices.today(city)
        self._saved[city] = (self._now(), price)
        return price


def demo_remember() -> None:
    clock = [0.0]
    real = FuelPrices()
    prices = RememberedPrices(real, seconds=60, now=lambda: clock[0])
    prices.today("Pune")
    prices.today("Pune")
    print(real.calls)
    clock[0] = 60.0
    prices.today("Pune")
    print(real.calls)


# =============================================================================
# 3. LAZY WORK IN PYTHON
# =============================================================================
"""
If you own the class, you may not need a proxy. cached_property runs the
method on first use, and keeps the result in the object.

Use a proxy when you cannot change the class, or want to keep the two jobs
apart.
"""


class Car:
    def __init__(self, model: str) -> None:
        self.model = model
        self.loads = 0

    @cached_property
    def photo(self) -> bytes:
        self.loads += 1
        return f"picture of {self.model}".encode()


def demo_cached_property() -> None:
    car = Car("Corolla")
    print(car.loads)
    print(car.photo, car.photo == car.photo)
    print(car.loads)


# =============================================================================
# 4. PASSING EVERYTHING ON
# =============================================================================
"""
Writing every method again is tiring when the class has thirty. Python calls
__getattr__ only for names that it did not find, so a proxy can pass all other
names to the real object.

The cost: editors and type checkers no longer know the methods. Special
methods such as len() are also not passed on. Prefer plain methods when there
are only a few.
"""


class CountingProxy:
    """Counts how often each name is used."""

    def __init__(self, real: object) -> None:
        self._real = real
        self.used: dict[str, int] = {}

    def __getattr__(self, name: str) -> object:
        value = getattr(self._real, name)  # an unknown name fails here
        self.used[name] = self.used.get(name, 0) + 1
        return value


def demo_pass_on() -> None:
    fleet = CountingProxy(Fleet(["Corolla"]))
    print(fleet.cars(), fleet.cars())
    print(fleet.used)


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Virtual proxy: create the real object only when needed.
2. Protection proxy: check permission first.
3. Caching proxy: remember answers, with a time limit.
4. If you own the class, cached_property may be enough.
5. A decorator adds behaviour. A proxy controls access. The code looks alike.

SYNTAX TO REMEMBER
    @cached_property
    def photo(self) -> bytes: ...

    def __getattr__(self, name: str) -> object:
        return getattr(self._real, name)
"""


if __name__ == "__main__":
    demos = [
        ("1. A proxy that checks permission", demo_permission),
        ("2. A proxy that remembers", demo_remember),
        ("3. Lazy work in Python", demo_cached_property),
        ("4. Passing everything on", demo_pass_on),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
