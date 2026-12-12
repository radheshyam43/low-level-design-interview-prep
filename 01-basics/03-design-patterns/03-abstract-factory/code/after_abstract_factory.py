from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Car:
    name: str


@dataclass(frozen=True)
class Card:
    name: str


class RentalKit(ABC):
    @abstractmethod
    def make_car(self) -> Car: ...

    @abstractmethod
    def make_card(self) -> Card: ...


class PetrolKit(RentalKit):
    def make_car(self) -> Car:
        return Car("petrol car")

    def make_card(self) -> Card:
        return Card("fuel card")


class ElectricKit(RentalKit):
    def make_car(self) -> Car:
        return Car("electric car")

    def make_card(self) -> Card:
        return Card("charging card")


def hand_over(kit: RentalKit) -> str:
    return f"{kit.make_car().name} with {kit.make_card().name}"


if __name__ == "__main__":
    print(hand_over(PetrolKit()))
    print(hand_over(ElectricKit()))
