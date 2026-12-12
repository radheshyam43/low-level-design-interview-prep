"""
BUILDER: GO DEEPER
==================
Build a complex object step by step, and check it at the end.

Read after_builder.py first. This file answers the next questions.

Key concepts:
1. Keyword arguments first      - often the only builder you need
2. When a builder wins          - parts are collected over time
3. Ready-made recipes           - functions for common combinations
4. A builder that never changes - safe to share and reuse

How to run:
    python builder_advanced.py
"""

from dataclasses import dataclass, field, replace


# =============================================================================
# 1. KEYWORD ARGUMENTS FIRST
# =============================================================================
"""
A dataclass with kw_only=True forces every field to be named. __post_init__
checks the rules. This covers most cases with far less code.

Many books describe the builder for languages without keyword arguments.
"""


@dataclass(frozen=True, kw_only=True)
class Booking:
    car: str
    days: int
    extras: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if self.days < 1:
            raise ValueError("Choose at least 1 day")


def demo_keyword_arguments() -> None:
    print(Booking(car="Corolla", days=3, extras=("gps",)))
    try:
        Booking("Corolla", 3)  # type: ignore[misc]
    except TypeError:
        print("TypeError: every field must be named")


# =============================================================================
# 2. WHEN A BUILDER WINS
# =============================================================================
"""
A trip is planned over several screens: first the cars, then the stops. Until
the end, it is not complete, and that is normal.

TripBuilder holds the unfinished trip. Trip is always complete and checked.
build() copies the lists into tuples, so changing the builder later does not
change a trip that was already built.
"""


@dataclass(frozen=True)
class Trip:
    cars: tuple[str, ...]
    stops: tuple[str, ...]


class TripBuilder:
    def __init__(self) -> None:
        self._cars: list[str] = []
        self._stops: list[str] = []

    def add_car(self, car: str) -> "TripBuilder":
        self._cars.append(car)
        return self

    def add_stop(self, stop: str) -> "TripBuilder":
        self._stops.append(stop)
        return self

    def build(self) -> Trip:
        missing = []
        if not self._cars:
            missing.append("a car")
        if len(self._stops) < 2:
            missing.append("two stops")
        if missing:  # report everything at once, not one error at a time
            raise ValueError(f"The trip needs {' and '.join(missing)}")
        return Trip(tuple(self._cars), tuple(self._stops))


def demo_collected_parts() -> None:
    builder = TripBuilder()
    try:
        builder.build()
    except ValueError as error:
        print(f"ValueError: {error}")
    print(builder.add_car("Defender").add_stop("Pune").add_stop("Goa").build())


# =============================================================================
# 3. READY-MADE RECIPES
# =============================================================================
"""
Some combinations are sold again and again. Give each one a name. In the
classic pattern, a class called the Director does this. In Python, a function
is enough.
"""


def weekend_trip(car: str, start: str, end: str) -> Trip:
    """There and back with one car."""
    return TripBuilder().add_car(car).add_stop(start).add_stop(end).add_stop(start).build()


def demo_recipes() -> None:
    print(weekend_trip("Corolla", "Pune", "Mahabaleshwar").stops)


# =============================================================================
# 4. A BUILDER THAT NEVER CHANGES
# =============================================================================
"""
With a normal builder, two bookings made from one half-filled builder affect
each other. Here every step returns a new builder, and the old one stays as it
was. So a half-filled builder is a safe starting point.
"""


@dataclass(frozen=True)
class OfferBuilder:
    car: str
    extras: tuple[str, ...] = field(default=())

    def add(self, extra: str) -> "OfferBuilder":
        return replace(self, extras=(*self.extras, extra))

    def build(self, days: int) -> Booking:
        return Booking(car=self.car, days=days, extras=self.extras)


def demo_unchanging_builder() -> None:
    base = OfferBuilder("Corolla").add("gps")
    family = base.add("child seat")
    print(base.build(2).extras)
    print(family.build(2).extras)


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Try keyword arguments and a dataclass first.
2. Use a builder when parts arrive over time.
3. Report every missing part in one error.
4. Copy lists in build(), so that later changes do not leak in.
5. Return a new builder from each step if it will be shared.

SYNTAX TO REMEMBER
    @dataclass(frozen=True, kw_only=True)
    class Booking: ...

    def add_car(self, car: str) -> "TripBuilder":
        ...
        return self
"""


if __name__ == "__main__":
    demos = [
        ("1. Keyword arguments first", demo_keyword_arguments),
        ("2. When a builder wins", demo_collected_parts),
        ("3. Ready-made recipes", demo_recipes),
        ("4. A builder that never changes", demo_unchanging_builder),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
