from abc import ABC, abstractmethod


class Car(ABC):
    def __init__(self, model: str) -> None:
        self.model = model

    # every car can keep this promise
    @abstractmethod
    def get_ready(self) -> str: ...


class FuelCar(Car):
    def refuel(self) -> str:
        return f"{self.model}: tank is full"

    def get_ready(self) -> str:
        return self.refuel()


class ElectricCar(Car):
    def charge(self) -> str:
        return f"{self.model}: battery is full"

    def get_ready(self) -> str:
        return self.charge()


def get_all_ready(cars: list[Car]) -> None:
    for car in cars:
        print(car.get_ready())


if __name__ == "__main__":
    cars = [FuelCar("Corolla"), ElectricCar("Nexon EV")]
    get_all_ready(cars)
