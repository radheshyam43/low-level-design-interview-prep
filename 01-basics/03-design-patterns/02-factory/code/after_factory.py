from abc import ABC, abstractmethod


class Car(ABC):
    @abstractmethod
    def rent(self, days: int) -> int: ...


class Hatchback(Car):
    def rent(self, days: int) -> int:
        return days * 500


class Suv(Car):
    def rent(self, days: int) -> int:
        return days * 900


class ElectricCar(Car):
    def rent(self, days: int) -> int:
        return days * 700


CARS: dict[str, type[Car]] = {
    "hatchback": Hatchback,
    "suv": Suv,
    "electric": ElectricCar,
}


def create_car(kind: str) -> Car:
    if kind not in CARS:
        raise ValueError(f"Unknown car: {kind}")
    return CARS[kind]()


def book(kind: str, days: int) -> str:
    return f"Booked for {create_car(kind).rent(days)}"


def quote(kind: str, days: int) -> int:
    return create_car(kind).rent(days)


if __name__ == "__main__":
    print(book("electric", 2))
    print(quote("electric", 2))
