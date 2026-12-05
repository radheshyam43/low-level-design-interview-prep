from abc import ABC, abstractmethod


class Car(ABC):
    def __init__(self, model: str) -> None:
        self.model = model

    @abstractmethod
    def rent_cost(self, days: int) -> int:
        """The total rent for this many days."""

    @abstractmethod
    def label(self) -> str:
        """A short price line to show the customer."""


class Hatchback(Car):
    def rent_cost(self, days: int) -> int:
        return days * 1000

    def label(self) -> str:
        return f"{self.model}: 1000 a day"


class Suv(Car):
    def rent_cost(self, days: int) -> int:
        return days * 1800

    def label(self) -> str:
        return f"{self.model}: 1800 a day"


class ElectricCar(Car):
    def rent_cost(self, days: int) -> int:
        return days * 600 + 2000  # cheaper per day, plus a one-time charging fee

    def label(self) -> str:
        return f"{self.model}: 600 a day + 2000 charging"


def cheapest(cars: list[Car], days: int) -> Car:
    if not cars:
        raise ValueError("No cars available")
    return min(cars, key=lambda car: car.rent_cost(days))


if __name__ == "__main__":
    cars = [Hatchback("Swift"), Suv("Defender"), ElectricCar("Nexon EV")]
    for days in [2, 10]:
        car = cheapest(cars, days)
        print(days, "days:", car.label(), "->", car.rent_cost(days))
