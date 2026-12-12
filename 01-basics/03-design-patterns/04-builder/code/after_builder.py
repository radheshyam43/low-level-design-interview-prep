from dataclasses import dataclass


@dataclass(frozen=True)
class Booking:
    car: str
    days: int
    gps: bool
    child_seat: bool
    driver: bool


class BookingBuilder:
    def __init__(self, car: str) -> None:
        self._car = car
        self._days = 0
        self._gps = False
        self._child_seat = False
        self._driver = False

    def for_days(self, days: int) -> "BookingBuilder":
        self._days = days
        return self

    def with_gps(self) -> "BookingBuilder":
        self._gps = True
        return self

    def with_child_seat(self) -> "BookingBuilder":
        self._child_seat = True
        return self

    def with_driver(self) -> "BookingBuilder":
        self._driver = True
        return self

    def build(self) -> Booking:
        if not self._car:
            raise ValueError("Choose a car")
        if self._days < 1:
            raise ValueError("Choose at least 1 day")
        return Booking(
            self._car,
            self._days,
            self._gps,
            self._child_seat,
            self._driver,
        )


if __name__ == "__main__":
    print(BookingBuilder("Corolla").for_days(3).with_gps().build())
    try:
        BookingBuilder("Corolla").with_gps().build()
    except ValueError as error:
        print(f"ValueError: {error}")
