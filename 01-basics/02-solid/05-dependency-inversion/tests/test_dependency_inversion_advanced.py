from datetime import timedelta

import pytest
from dependency_inversion_advanced import (
    BrokenSender,
    CarHold,
    CloudMessages,
    CloudSender,
    FakeClock,
    FallbackSender,
    RentalService,
    build_service,
    remind,
    rent_total,
)


class FakeSender:
    def __init__(self) -> None:
        self.sent: list[str] = []

    def send(self, phone: str, text: str) -> None:
        self.sent.append(text)


class BuggySender:
    def send(self, phone: str, text: str) -> None:
        raise TypeError("a bug")


def test_sender_can_be_a_parameter() -> None:
    sender = FakeSender()
    remind("9000000001", sender)
    assert sender.sent == ["Please return the car today"]


def test_adapter_fits_the_library_to_our_interface() -> None:
    cloud = CloudMessages()
    RentalService(CloudSender(cloud)).book("9000000001", "Defender")
    assert cloud.outbox == [{"to": "+919000000001", "body": "Defender is booked"}]


def test_build_service(capsys: pytest.CaptureFixture[str]) -> None:
    build_service("print").book("9000000001", "Corolla")
    assert "Corolla is booked" in capsys.readouterr().out
    with pytest.raises(ValueError, match="Unknown channel"):
        build_service("pigeon")


@pytest.mark.parametrize(("minutes", "active"), [(9, True), (10, False)])
def test_hold_ends_after_ten_minutes(minutes: int, active: bool) -> None:
    clock = FakeClock()
    hold = CarHold(now=clock)
    clock.time += timedelta(minutes=minutes)
    assert hold.is_active() is active


def test_hold_uses_the_real_clock_by_default() -> None:
    assert CarHold().is_active()


def test_fallback_stops_at_the_first_working_sender() -> None:
    first, second = FakeSender(), FakeSender()
    FallbackSender(BrokenSender(), first, second).send("9000000001", "Hello")
    assert (first.sent, second.sent) == (["Hello"], [])


def test_fallback_reports_when_all_are_down() -> None:
    with pytest.raises(ConnectionError, match="no sender is working"):
        FallbackSender(BrokenSender()).send("9000000001", "Hello")


def test_fallback_does_not_hide_a_bug() -> None:
    spare = FakeSender()
    with pytest.raises(TypeError):
        FallbackSender(BuggySender(), spare).send("9000000001", "Hello")
    assert spare.sent == []


def test_rent_total() -> None:
    assert rent_total([2, 3], rate=500) == 2500
