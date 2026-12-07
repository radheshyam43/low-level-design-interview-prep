from dataclasses import dataclass, field
from enum import Enum
from typing import Protocol


class CarStatus(Enum):
    AVAILABLE = "available"
    RENTED = "rented"
    IN_SERVICE = "in service"


@dataclass(frozen=True)
class Plate:
    number: str


class Notifier(Protocol):
    def send(self, message: str) -> None: ...


@dataclass
class RentalCar:
    model: str
    plate: Plate
    # km of each trip
    trips: list[int] = field(default_factory=list)
    status: CarStatus = CarStatus.AVAILABLE

    def move_to(self, status: CarStatus, notifier: Notifier) -> None:
        self.status = status
        notifier.send(f"{self.model} {self.plate.number} is now {status.value}")


class PrintNotifier:  # no inheritance needed: it has send()
    def send(self, message: str) -> None:
        print(message)


if __name__ == "__main__":
    print(Plate("KA01AB1234") == Plate("KA01AB1234"))
    car = RentalCar("Corolla", Plate("KA01AB1234"), [120])
    car.move_to(CarStatus.RENTED, PrintNotifier())
    print(car)
