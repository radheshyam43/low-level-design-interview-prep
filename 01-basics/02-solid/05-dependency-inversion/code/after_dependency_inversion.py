from typing import Protocol


class Sender(Protocol):
    def send(self, phone: str, text: str) -> None: ...


class SmsSender:
    def send(self, phone: str, text: str) -> None:
        raise ConnectionError("the SMS service is down")


class WhatsAppSender:
    def send(self, phone: str, text: str) -> None:
        print(f"WhatsApp to {phone}: {text}")


class RentalService:
    def __init__(self, sender: Sender) -> None:
        self._sender = sender

    def book(self, phone: str, car: str) -> None:
        self._sender.send(phone, f"{car} is booked")


if __name__ == "__main__":
    # SMS is down today: only this line changes
    service = RentalService(WhatsAppSender())
    service.book("9000000001", "Corolla")
