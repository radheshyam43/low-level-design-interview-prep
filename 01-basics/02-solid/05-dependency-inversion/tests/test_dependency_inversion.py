import after_dependency_inversion as after
import before_dependency_inversion as before
import pytest


class FakeSender:
    def __init__(self) -> None:
        self.sent: list[tuple[str, str]] = []

    def send(self, phone: str, text: str) -> None:
        self.sent.append((phone, text))


def test_before_the_service_is_stuck_with_sms() -> None:
    with pytest.raises(ConnectionError):
        before.RentalService().book("9000000001", "Corolla")


def test_after_a_fake_sender_is_enough() -> None:
    sender = FakeSender()
    after.RentalService(sender).book("9000000001", "Corolla")
    assert sender.sent == [("9000000001", "Corolla is booked")]


def test_whatsapp_works_without_changing_the_service(capsys: pytest.CaptureFixture[str]) -> None:
    after.RentalService(after.WhatsAppSender()).book("9000000001", "Corolla")
    assert capsys.readouterr().out == "WhatsApp to 9000000001: Corolla is booked\n"


def test_the_service_does_not_hide_a_failure() -> None:
    with pytest.raises(ConnectionError):
        after.RentalService(after.SmsSender()).book("9000000001", "Corolla")
