class Plate:
    def __init__(self, number: str) -> None:
        self.number = number


class RentalCar:
    def __init__(self, model: str) -> None:
        self.model = model
        self.status = "available"


if __name__ == "__main__":
    # same values, still not equal
    print(Plate("KA01AB1234") == Plate("KA01AB1234"))
    car = RentalCar("Corolla")
    car.status = "rentd"  # typo: nobody notices
    print(car.status == "rented")
