class Car:
    def __init__(self, brand: str, model: str) -> None:
        self.brand = brand
        self.model = model

    def describe(self) -> str:
        return f"{self.brand} {self.model} is ready to rent"

    def range_km(self, percent_full: int) -> int:
        """percent_full: how full the tank or battery is, 0 to 100, for every car."""
        return percent_full * 6  # a full tank goes 600 km


class PetrolCar(Car):
    pass


class ElectricCar(Car):
    def describe(self) -> str:
        return super().describe() + " (electric)"

    def range_km(self, percent_full: int) -> int:
        return percent_full * 4  # a full battery goes 400 km


if __name__ == "__main__":
    for car in [PetrolCar("Toyota", "Corolla"), ElectricCar("Tata", "Nexon EV")]:
        print(car.describe())
        print(car.range_km(40), "km")
