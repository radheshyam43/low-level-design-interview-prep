"""
OPEN/CLOSED: GO DEEPER
======================
Open for extension, closed for modification: add a feature by adding code,
not by editing code that already works.

Read after_open_closed.py first. This file answers the next questions.

Key concepts:
1. Three ways to extend - a class, a function, or a row of data
2. Combining rules      - build big rules from small ones
3. A registry           - turn a name from a web form into the right rule
4. Listeners            - let others react without editing the service
5. When an if is fine   - do not plan for changes that may never come

How to run:
    python open_closed_advanced.py
"""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol


# =============================================================================
# 1. THREE WAYS TO EXTEND
# =============================================================================
"""
    a class       the rule has its own data or several methods
    a function    the rule is one small calculation
    data          only the numbers differ, so no new code is needed

Pick the simplest one that fits. If every discount is "some percent off", a
dict is better than ten classes.
"""

Rule = Callable[[int], int]  # takes the rent, returns the amount to take off


@dataclass(frozen=True)
class PercentOff:
    """A class: each object keeps its own percent."""

    percent: int

    def __call__(self, rent: int) -> int:
        return rent * self.percent // 100


def first_ride(rent: int) -> int:
    """A function: one rule with no data to keep."""
    return min(100, rent)


CITY_PERCENT = {"Pune": 5, "Delhi": 8}  # data: a new city is a new row


def city_discount(city: str) -> Rule:
    return PercentOff(CITY_PERCENT[city])


def total(rent: int, rule: Rule) -> int:
    return rent - rule(rent)


def demo_three_ways() -> None:
    print(total(1000, PercentOff(10)))
    print(total(1000, first_ride))
    print(total(1000, city_discount("Delhi")))


# =============================================================================
# 2. COMBINING RULES
# =============================================================================
"""
"Use the best offer" and "add the offers together" are also rules. Each one
takes other rules, and can be used wherever a single rule can.

total() does not change, and it does not know that it received a group.
"""


class BestOf:
    def __init__(self, *rules: Rule) -> None:
        self._rules = rules

    def __call__(self, rent: int) -> int:
        return max((rule(rent) for rule in self._rules), default=0)


class AddedUp:
    def __init__(self, *rules: Rule) -> None:
        self._rules = rules

    def __call__(self, rent: int) -> int:
        # together, the offers must not be worth more than the rent
        return min(rent, sum(rule(rent) for rule in self._rules))


def demo_combining() -> None:
    offers = [PercentOff(15), first_ride]
    print(total(1000, BestOf(*offers)))
    print(total(1000, AddedUp(*offers)))


# =============================================================================
# 3. A REGISTRY
# =============================================================================
"""
A web form sends text such as "weekend". Something must turn it into a rule.
A registry is a dict that maps each name to its rule. The decorator adds a
rule to the dict, next to the rule's own code.

An unknown name is an error here. In before_open_closed.py it quietly gave
the full price.

A rule registers when its file is imported. If nobody imports the file, the
rule is missing.
"""

RULES: dict[str, Rule] = {}


def register(name: str) -> Callable[[Rule], Rule]:
    def save(rule: Rule) -> Rule:
        if name in RULES:
            raise ValueError(f"{name} is already registered")
        RULES[name] = rule
        return rule

    return save


@register("weekend")
def weekend(rent: int) -> int:
    return rent * 10 // 100


@register("student")
def student(rent: int) -> int:
    return rent * 15 // 100


def find_rule(name: str) -> Rule:
    if name not in RULES:
        raise ValueError(f"Unknown discount: {name}")
    return RULES[name]


def demo_registry() -> None:
    print(total(1000, find_rule("student")))
    try:
        find_rule("studnet")
    except ValueError as error:
        print(f"ValueError: {error}")


# =============================================================================
# 4. LISTENERS
# =============================================================================
"""
After a booking, the app sends an SMS. Later it must also add loyalty points.
Without listeners, every new step means editing BookingDesk.

Here BookingDesk tells each listener, and does not know what they do. This is
the idea behind the Observer pattern.
"""


class BookingListener(Protocol):
    def booked(self, car: str) -> None: ...


class LoyaltyPoints:
    def __init__(self) -> None:
        self.points = 0

    def booked(self, car: str) -> None:
        self.points += 10


class BookingLog:
    def __init__(self) -> None:
        self.cars: list[str] = []

    def booked(self, car: str) -> None:
        self.cars.append(car)


class BookingDesk:
    def __init__(self, listeners: list[BookingListener]) -> None:
        self._listeners = listeners

    def book(self, car: str) -> None:
        for listener in self._listeners:
            listener.booked(car)


def demo_listeners() -> None:
    points, log = LoyaltyPoints(), BookingLog()
    desk = BookingDesk([points, log])
    desk.book("Corolla")
    desk.book("Defender")
    print(points.points, log.cars)


# =============================================================================
# 5. WHEN AN IF IS FINE
# =============================================================================
"""
No class is closed to every change. We choose which changes to make easy, and
each choice adds classes that people must read.

    two cases that rarely change    keep the if
    a third or fourth case          move the cases into classes or a dict
    the same if in several places   move it now

Wait for a real second or third case. It shows what really varies.
"""


def deposit(is_member: bool) -> int:
    return 1000 if is_member else 3000  # two cases, one place: leave it


def demo_simple_if() -> None:
    print(deposit(is_member=True), deposit(is_member=False))


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Extend with a class, a function or data: the simplest one that fits.
2. A group of rules can act as one rule.
3. Use a registry to turn names into rules, and fail on unknown names.
4. Use listeners when other code must react to an event.
5. Keep a small if until real new cases arrive.

SYNTAX TO REMEMBER
    Rule = Callable[[int], int]

    @register("weekend")
    def weekend(rent: int) -> int: ...
"""


if __name__ == "__main__":
    demos = [
        ("1. Three ways to extend", demo_three_ways),
        ("2. Combining rules", demo_combining),
        ("3. A registry", demo_registry),
        ("4. Listeners", demo_listeners),
        ("5. When an if is fine", demo_simple_if),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
