class SmsSender:
    def send(self, phone: str, text: str) -> None:
        raise ConnectionError("the SMS service is down")


class RentalService:
    def __init__(self) -> None:
        # the service builds its own sender, so nobody can swap it
        self._sender = SmsSender()

    def book(self, phone: str, car: str) -> None:
        self._sender.send(phone, f"{car} is booked")


if __name__ == "__main__":
    try:
        RentalService().book("9000000001", "Corolla")
    except ConnectionError as error:
        # to use WhatsApp today, we must edit RentalService
        print(f"ConnectionError: {error}")
