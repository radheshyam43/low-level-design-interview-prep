from abc import ABC, abstractmethod


class Channel(ABC):
    @abstractmethod
    def deliver(self, text: str) -> str: ...


class Sms(Channel):
    def deliver(self, text: str) -> str:
        return f"SMS: {text}"


class WhatsApp(Channel):
    def deliver(self, text: str) -> str:
        return f"WhatsApp: {text}"


class Email(Channel):
    def deliver(self, text: str) -> str:
        return f"Email: {text}"


class Message(ABC):
    def __init__(self, channel: Channel) -> None:
        self._channel = channel

    @abstractmethod
    def text(self, name: str) -> str: ...

    def send(self, name: str) -> str:
        return self._channel.deliver(self.text(name))


class Reminder(Message):
    def text(self, name: str) -> str:
        return f"{name}, return the car today"


class Receipt(Message):
    def text(self, name: str) -> str:
        return f"{name}, thank you for paying"


if __name__ == "__main__":
    print(Reminder(WhatsApp()).send("Ravi"))
    print(Reminder(Email()).send("Asha"))
    print(Receipt(Email()).send("Asha"))
