class Car:
    def __init__(self, model: str) -> None:
        self.model = model
        self.km = 0


class PetrolCar(Car):
    def range_km(self, percent_full: int) -> int:
        return percent_full * 6


class ElectricCar(Car):
    def range_km(self, percent_full: int) -> int:
        return percent_full * 4


if __name__ == "__main__":
    corolla = PetrolCar("Corolla")
    corolla.km = 45_000
    corolla = ElectricCar("Corolla")  # converting to electric means a new object
    print(corolla.km)  # its 45,000 km are lost
