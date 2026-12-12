class BookingState:
    name = ""

    def pick_up(self) -> "BookingState":
        raise ValueError(f"Cannot pick up: {self.name}")

    def cancel(self) -> "BookingState":
        raise ValueError(f"Cannot cancel: {self.name}")

    def give_back(self) -> "BookingState":
        raise ValueError(f"Cannot give back: {self.name}")


class Booked(BookingState):
    name = "booked"

    def pick_up(self) -> BookingState:
        return PickedUp()

    def cancel(self) -> BookingState:
        return Cancelled()


class PickedUp(BookingState):
    name = "picked up"

    def give_back(self) -> BookingState:
        return Returned()


class Returned(BookingState):
    name = "returned"


class Cancelled(BookingState):
    name = "cancelled"


class Booking:
    def __init__(self) -> None:
        self._state: BookingState = Booked()

    @property
    def status(self) -> str:
        return self._state.name

    def pick_up(self) -> None:
        self._state = self._state.pick_up()

    def cancel(self) -> None:
        self._state = self._state.cancel()

    def give_back(self) -> None:
        self._state = self._state.give_back()


if __name__ == "__main__":
    booking = Booking()
    booking.pick_up()
    try:
        booking.cancel()
    except ValueError as error:
        print(f"ValueError: {error}")
    booking.give_back()
    print(booking.status)
