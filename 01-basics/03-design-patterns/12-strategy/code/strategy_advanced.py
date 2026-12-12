"""
STRATEGY: GO DEEPER
===================
One job, several ways to do it, and an object that holds the chosen way.

Read after_strategy.py first. This file answers the next questions.

Key concepts:
1. Functions as strategies     - no classes needed for a single method
2. Strategies with settings    - one rule, different numbers
3. Choose the best one         - compare all the strategies
4. Strategy and its neighbours - state, template method and bridge

How to run:
    python strategy_advanced.py
"""

from collections.abc import Callable
from dataclasses import dataclass
from functools import partial


# =============================================================================
# 1. FUNCTIONS AS STRATEGIES
# =============================================================================
"""
In Python, functions are objects, so a function can be the strategy. You use
this every day: the key in sorted(cars, key=...) is a strategy.

Use a class when the strategy has several methods, or data to remember.
"""


@dataclass(frozen=True)
class Car:
    model: str
    price: int
    km_away: int


CARS = [Car("Corolla", 500, 8), Car("Swift", 400, 12), Car("Defender", 900, 1)]


def cheapest(car: Car) -> int:
    return car.price


def nearest(car: Car) -> int:
    return car.km_away


def suggest(cars: list[Car], order: Callable[[Car], int]) -> str:
    return min(cars, key=order).model


def demo_functions() -> None:
    print(suggest(CARS, cheapest))
    print(suggest(CARS, nearest))


# =============================================================================
# 2. STRATEGIES WITH SETTINGS
# =============================================================================
"""
A monthly plan for 10 rupees per km, and a normal one for 12, are the same rule
with another number. Do not write two classes.

Use a frozen dataclass, or partial(), which fixes some arguments of a function.
"""


@dataclass(frozen=True)
class Trip:
    days: int
    km: int


Plan = Callable[[Trip], int]


@dataclass(frozen=True)
class PerKm:
    rate: int
    free_km: int = 0

    def __call__(self, trip: Trip) -> int:
        return max(trip.km - self.free_km, 0) * self.rate


def per_day(trip: Trip, rate: int) -> int:
    return trip.days * rate


def demo_settings() -> None:
    trip = Trip(days=3, km=150)
    plans: list[Plan] = [PerKm(12), PerKm(15, free_km=100), partial(per_day, rate=500)]
    print([plan(trip) for plan in plans])


# =============================================================================
# 3. CHOOSE THE BEST ONE
# =============================================================================
"""
Because all plans take the same input, the app can try each one and offer the
cheapest. The function below does not know any plan by name.
"""


def best_plan(trip: Trip, plans: dict[str, Plan]) -> tuple[str, int]:
    if not plans:
        raise ValueError("no plans to choose from")
    name = min(plans, key=lambda n: plans[n](trip))
    return name, plans[name](trip)


def demo_best_plan() -> None:
    plans: dict[str, Plan] = {
        "per km": PerKm(12),
        "per day": partial(per_day, rate=500),
    }
    print(best_plan(Trip(days=3, km=50), plans))
    print(best_plan(Trip(days=1, km=200), plans))


# =============================================================================
# 4. STRATEGY AND ITS NEIGHBOURS
# =============================================================================
"""
    strategy          the caller chooses the way, and it usually stays
    state             the object changes its own behaviour as it moves on
    template method   the steps are fixed, and a child class fills some in
    bridge            two sides vary, not one

Strategy and state have the same structure. Ask who makes the change. Below,
the customer picks the plan, so it is a strategy. If the rental switched plans
by itself after 1000 km, it would be closer to a state.
"""


class Rental:
    def __init__(self, plan: Plan) -> None:
        self.plan = plan

    def bill(self, trip: Trip) -> int:
        return self.plan(trip)


def demo_neighbours() -> None:
    rental = Rental(PerKm(12))
    print(rental.bill(Trip(days=1, km=200)))
    rental.plan = partial(per_day, rate=500)  # the customer asked for it
    print(rental.bill(Trip(days=1, km=200)))


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. A function is the simplest strategy.
2. Use settings for a different number, not a new class.
3. All strategies share the same input, so you can compare them.
4. Strategy: chosen from outside. State: changes from inside.

SYNTAX TO REMEMBER
    Plan = Callable[[Trip], int]

    partial(per_day, rate=500)
    min(cars, key=cheapest)
"""


if __name__ == "__main__":
    demos = [
        ("1. Functions as strategies", demo_functions),
        ("2. Strategies with settings", demo_settings),
        ("3. Choose the best one", demo_best_plan),
        ("4. Strategy and its neighbours", demo_neighbours),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
