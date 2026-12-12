from abc import ABC, abstractmethod


class Rental(ABC):
    @abstractmethod
    def cost(self) -> int: ...

    @abstractmethod
    def label(self) -> str: ...


class BasicRental(Rental):
    def __init__(self, car: str, price: int) -> None:
        self._car = car
        self._price = price

    def cost(self) -> int:
        return self._price

    def label(self) -> str:
        return self._car


class Extra(Rental):
    def __init__(self, rental: Rental) -> None:
        self._rental = rental


class Gps(Extra):
    def cost(self) -> int:
        return self._rental.cost() + 100

    def label(self) -> str:
        return f"{self._rental.label()} + GPS"


class ChildSeat(Extra):
    def cost(self) -> int:
        return self._rental.cost() + 150

    def label(self) -> str:
        return f"{self._rental.label()} + child seat"


if __name__ == "__main__":
    rental = ChildSeat(ChildSeat(Gps(BasicRental("Corolla", 1000))))
    print(rental.label())
    print(rental.cost())
