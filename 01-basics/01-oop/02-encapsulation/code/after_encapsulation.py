class Car:
    def __init__(self, model: str) -> None:
        self.model = model
        self._km = 0  # odometer: only ever goes up
        self._trip_km = 0  # trip meter: the driver may reset it

    @property
    def km(self) -> int:
        return self._km

    @property
    def trip_km(self) -> int:
        return self._trip_km

    def drive(self, km: int) -> None:
        if km <= 0:
            raise ValueError("km must be positive")
        self._km += km
        self._trip_km += km

    def reset_trip(self) -> None:
        self._trip_km = 0


if __name__ == "__main__":
    car = Car("Corolla")
    car.drive(120)
    car.reset_trip()
    car.drive(30)
    print(car.km, car.trip_km)
    try:
        car.drive(-500)
    except ValueError as error:
        print(error)
