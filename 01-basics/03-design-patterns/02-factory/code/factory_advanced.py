"""
FACTORY: GO DEEPER
==================
One place decides which class to create.

Read after_factory.py first. This file answers the next questions.

Key concepts:
1. Factory Method                - the parent runs the steps, and a child creates the object
2. Named constructors            - a classmethod that builds from another format
3. Factories with settings       - a function that returns a ready-made factory
4. Cars that register themselves - no shared list to edit

How to run:
    python factory_advanced.py
"""

from abc import ABC, abstractmethod
from collections.abc import Callable
from dataclasses import dataclass


# =============================================================================
# 1. FACTORY METHOD
# =============================================================================
"""
The classic pattern from the Gang of Four book. Branch.hand_over() needs a car,
but does not know which one. It calls make_car(), and each child branch
overrides that one method.

    simple factory    one function chooses by a name
    factory method    the choice is made by which child class you use
"""


class Car(ABC):
    label: str


class SnowCar(Car):
    label = "4x4 with snow tyres"


class CityCar(Car):
    label = "small hatchback"


class Branch(ABC):
    @abstractmethod
    def make_car(self) -> Car: ...  # the factory method

    def hand_over(self) -> str:
        car = self.make_car()
        return f"Cleaned and handed over: {car.label}"


class MountainBranch(Branch):
    def make_car(self) -> Car:
        return SnowCar()


class CityBranch(Branch):
    def make_car(self) -> Car:
        return CityCar()


def demo_factory_method() -> None:
    for branch in [MountainBranch(), CityBranch()]:
        print(branch.hand_over())


# =============================================================================
# 2. NAMED CONSTRUCTORS
# =============================================================================
"""
A class can have only one __init__. A classmethod is a clear extra way to
create it, with a name that says what the input is.

It uses cls, not Booking, so a child class gets its own type back.
"""


@dataclass(frozen=True)
class Booking:
    model: str
    days: int

    @classmethod
    def from_text(cls, text: str) -> "Booking":
        """Read text such as 'Corolla,3'."""
        model, days = text.split(",")
        return cls(model.strip(), int(days))

    @classmethod
    def weekend(cls, model: str) -> "Booking":
        return cls(model, days=2)


def demo_named_constructors() -> None:
    print(Booking.from_text("Corolla, 3"))
    print(Booking.weekend("Defender"))


# =============================================================================
# 3. FACTORIES WITH SETTINGS
# =============================================================================
"""
Sometimes the classes need different arguments. Store functions in the dict,
not classes. Each function knows how to build its own object.

The functions run only when asked, so nothing is created that is not needed.
"""


@dataclass(frozen=True)
class RentalCar:
    model: str
    seats: int
    charger_included: bool = False


MAKERS: dict[str, Callable[[], RentalCar]] = {
    "family": lambda: RentalCar("Innova", seats=7),
    "electric": lambda: RentalCar("Nexon EV", seats=5, charger_included=True),
}


def make(kind: str) -> RentalCar:
    if kind not in MAKERS:
        raise ValueError(f"Unknown kind: {kind}. Choose from {', '.join(sorted(MAKERS))}")
    return MAKERS[kind]()


def demo_factories_with_settings() -> None:
    print(make("electric"))
    try:
        make("boat")
    except ValueError as error:
        print(f"ValueError: {error}")


# =============================================================================
# 4. CARS THAT REGISTER THEMSELVES
# =============================================================================
"""
__init_subclass__ runs when a child class is defined. The parent can use it to
add the child to the dict, so a new vehicle is only a new class.

The cost: the dict now fills itself, which is harder to follow. The child's
file must also be imported, or the child is missing. A plain dict is clearer
for a small app.
"""


class Vehicle:
    kinds: dict[str, type["Vehicle"]] = {}

    def __init_subclass__(cls, kind: str) -> None:
        super().__init_subclass__()
        if kind in Vehicle.kinds:
            raise ValueError(f"{kind} is already registered")
        Vehicle.kinds[kind] = cls


class Scooter(Vehicle, kind="scooter"):
    pass


class Van(Vehicle, kind="van"):
    pass


def demo_self_registering() -> None:
    print(sorted(Vehicle.kinds))
    print(type(Vehicle.kinds["van"]()).__name__)


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Use a factory method when child classes decide what to create.
2. Use a classmethod for a second way to build one class.
3. Store functions when each kind needs different arguments.
4. Name the allowed kinds in the error message.
5. Self-registering classes are handy, but harder to follow.

SYNTAX TO REMEMBER
    CARS: dict[str, type[Car]] = {"suv": Suv}

    @classmethod
    def from_text(cls, text: str) -> "Booking": ...

    def __init_subclass__(cls, kind: str) -> None: ...
"""


if __name__ == "__main__":
    demos = [
        ("1. Factory Method", demo_factory_method),
        ("2. Named constructors", demo_named_constructors),
        ("3. Factories with settings", demo_factories_with_settings),
        ("4. Cars that register themselves", demo_self_registering),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
