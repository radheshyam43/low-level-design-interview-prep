class Booking:
    def __init__(
        self,
        car: str,
        days: int,
        child_seat: bool,
        gps: bool,
        driver: bool,
    ) -> None:
        self.car = car
        self.days = days
        self.child_seat = child_seat
        self.gps = gps
        self.driver = driver


if __name__ == "__main__":
    # the customer wanted GPS, but which True is which?
    booking = Booking("Corolla", 3, True, False, False)
    print("gps:", booking.gps)
    print("child seat:", booking.child_seat)
    print("days:", Booking("Corolla", 0, False, False, False).days)
