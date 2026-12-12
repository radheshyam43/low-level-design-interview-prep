"""
ABSTRACT FACTORY: GO DEEPER
===========================
One factory makes a whole family of objects that fit together.

Read after_abstract_factory.py first. This file answers the next questions.

Key concepts:
1. Choose the family once - one decision, at the start of the app
2. A shorter version      - a dataclass that holds the functions
3. The hard part          - a new product changes every kit

How to run:
    python abstract_factory_advanced.py
"""

from abc import ABC, abstractmethod
from collections.abc import Callable
from dataclasses import dataclass


# =============================================================================
# 1. CHOOSE THE FAMILY ONCE
# =============================================================================
"""
The branch type is read once, from the settings. After that, the code only
sees a Kit, and never checks the branch type again.
"""


@dataclass(frozen=True)
class Car:
    name: str


@dataclass(frozen=True)
class Card:
    name: str

    def pay(self, amount: int) -> str:
        return f"Paid {amount} by {self.name}"


class Kit(ABC):
    @abstractmethod
    def make_car(self) -> Car: ...

    @abstractmethod
    def make_card(self) -> Card: ...


class PetrolKit(Kit):
    def make_car(self) -> Car:
        return Car("petrol car")

    def make_card(self) -> Card:
        return Card("fuel card")


class ElectricKit(Kit):
    def make_car(self) -> Car:
        return Car("electric car")

    def make_card(self) -> Card:
        return Card("charging card")


KITS: dict[str, type[Kit]] = {"petrol": PetrolKit, "electric": ElectricKit}


class RentalCounter:
    def __init__(self, kit: Kit) -> None:
        self._kit = kit

    def serve(self) -> str:
        car, card = self._kit.make_car(), self._kit.make_card()
        return f"{car.name}: {card.pay(300)}"


def open_counter(branch_type: str) -> RentalCounter:
    if branch_type not in KITS:
        raise ValueError(f"Unknown branch type: {branch_type}")
    return RentalCounter(KITS[branch_type]())


def demo_choose_once() -> None:
    print(open_counter("electric").serve())


# =============================================================================
# 2. A SHORTER VERSION
# =============================================================================
"""
Each kit is only a pair of functions, so a small dataclass can hold them. A new
family is then one object, not a new class.

Use classes when a kit needs its own data or helper methods.
"""


@dataclass(frozen=True)
class SimpleKit:
    make_car: Callable[[], Car]
    make_card: Callable[[], Card]


HYBRID = SimpleKit(
    make_car=lambda: Car("hybrid car"),
    make_card=lambda: Card("fuel and charging card"),
)


def demo_shorter() -> None:
    print(HYBRID.make_car().name, "with", HYBRID.make_card().name)


# =============================================================================
# 3. THE HARD PART
# =============================================================================
"""
    new family (hybrid)      one new kit, and nothing else changes
    new product (toll tag)   every kit needs a new method

This is the main weakness of the pattern. If most kits use the same product,
give the parent a default, and override it only where it differs.

Use it when the set of products is stable and the families grow.
"""


class TaggedKit(Kit):
    def make_toll_tag(self) -> str:
        return "standard toll tag"  # a default, so old kits keep working


class PetrolTaggedKit(TaggedKit, PetrolKit):
    pass


class ElectricTaggedKit(TaggedKit, ElectricKit):
    def make_toll_tag(self) -> str:
        return "free toll tag"  # electric cars pay no toll here


def demo_new_product() -> None:
    for kit in [PetrolTaggedKit(), ElectricTaggedKit()]:
        print(kit.make_car().name, "with", kit.make_toll_tag())


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Choose the family once, where the app starts.
2. In Python, a dataclass of functions can replace the classes.
3. New families are cheap, and new products are expensive.
4. A default method softens the cost of a new product.

SYNTAX TO REMEMBER
    class RentalKit(ABC):
        @abstractmethod
        def make_car(self) -> Car: ...

    KITS: dict[str, type[Kit]] = {"petrol": PetrolKit}
"""


if __name__ == "__main__":
    demos = [
        ("1. Choose the family once", demo_choose_once),
        ("2. A shorter version", demo_shorter),
        ("3. The hard part", demo_new_product),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
