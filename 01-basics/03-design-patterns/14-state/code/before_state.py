class Booking:
    def __init__(self) -> None:
        self.status = "booked"

    def pick_up(self) -> None:
        if self.status != "booked":
            raise ValueError("cannot pick up")
        self.status = "picked up"

    def cancel(self) -> str:
        if self.status == "returned":  # forgot about "picked up"
            raise ValueError("cannot cancel")
        self.status = "cancelled"
        return "full refund"


if __name__ == "__main__":
    booking = Booking()
    booking.pick_up()
    print(booking.cancel())  # the car is on the highway
