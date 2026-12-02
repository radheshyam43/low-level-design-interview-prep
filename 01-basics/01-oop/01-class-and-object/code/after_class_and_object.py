class Car:
    def __init__(self, brand: str, model: str) -> None:
        self.brand = brand
        self.model = model
        self.km = 0

    def drive(self, km: int) -> None:
        self.km += km

    def describe(self) -> str:
        return f"{self.brand} {self.model}, {self.km} km"


if __name__ == "__main__":
    asha_car = Car("Toyota", "Corolla")
    ravi_car = Car("Land Rover", "Defender")
    asha_car.drive(120)
    asha_car.drive(30)
    ravi_car.drive(40)
    print(asha_car.describe())
    print(ravi_car.describe())
