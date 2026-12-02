class Car:
    def __init__(self, model: str) -> None:
        self.model = model
        self.km = 0


if __name__ == "__main__":
    car = Car("Corolla")
    car.km += 45_000  # a year of driving
    car.km = 5_000  # rolled back before selling the car: nobody stops this
    print(car.km)
