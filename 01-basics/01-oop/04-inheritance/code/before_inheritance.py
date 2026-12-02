class PetrolCar:
    def __init__(self, brand: str, model: str) -> None:
        self.brand = brand
        self.model = model

    def describe(self) -> str:
        return f"{self.brand} {self.model} is ready to rent"

    def range_km(self, percent_full: int) -> int:
        return percent_full * 6  # a full tank goes 600 km


class ElectricCar:
    def __init__(self, brand: str, model: str) -> None:
        self.brand = brand
        self.model = model

    def describe(self) -> str:
        return f"{self.brand} {self.model} is available"  # copied, then changed in one place only

    def range_km(self, percent_full: int) -> int:
        return percent_full * 4  # a full battery goes 400 km


if __name__ == "__main__":
    print(PetrolCar("Toyota", "Corolla").describe())
    print(ElectricCar("Tata", "Nexon EV").describe())
