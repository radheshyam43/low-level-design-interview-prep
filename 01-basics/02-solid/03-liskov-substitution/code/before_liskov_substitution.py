class Car:
    def __init__(self, model: str) -> None:
        self.model = model

    def refuel(self) -> str:
        return f"{self.model}: tank is full"


class ElectricCar(Car):
    def refuel(self) -> str:
        raise RuntimeError(f"{self.model} has no fuel tank")


def refuel_all(cars: list[Car]) -> None:
    for car in cars:
        print(car.refuel())


if __name__ == "__main__":
    cars = [Car("Corolla"), ElectricCar("Nexon EV"), Car("Defender")]
    try:
        refuel_all(cars)
    except RuntimeError as error:
        # the loop stopped, so the Defender was never refuelled
        print(f"RuntimeError: {error}")
