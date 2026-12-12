from dataclasses import dataclass


@dataclass(frozen=True)
class Car:
    litres_missing: int
    damaged: bool


class FuelCheck:
    def charge(self, car: Car) -> int:
        return car.litres_missing * 100


class DamageCheck:
    def charge(self, car: Car) -> int:
        return 2000 if car.damaged else 0


class Deposit:
    def refund(self, charges: int) -> int:
        return max(5000 - charges, 0)


class ReturnDesk:
    def __init__(self) -> None:
        self._fuel = FuelCheck()
        self._damage = DamageCheck()
        self._deposit = Deposit()

    def return_car(self, car: Car) -> int:
        charges = self._fuel.charge(car) + self._damage.charge(car)
        return self._deposit.refund(charges)


def front_desk(car: Car) -> int:
    return ReturnDesk().return_car(car)


def mobile_app(car: Car) -> int:
    return ReturnDesk().return_car(car)


if __name__ == "__main__":
    car = Car(litres_missing=5, damaged=True)
    print(front_desk(car))
    print(mobile_app(car))
