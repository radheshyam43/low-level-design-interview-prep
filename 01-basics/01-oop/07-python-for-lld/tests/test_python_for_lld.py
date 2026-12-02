from dataclasses import FrozenInstanceError

import pytest
from after_python_for_lld import CarStatus, Plate, RentalCar


class FakeNotifier:
    def __init__(self) -> None:
        self.messages: list[str] = []

    def send(self, message: str) -> None:
        self.messages.append(message)


def test_plates_compare_by_value() -> None:
    assert Plate("KA01AB1234") == Plate("KA01AB1234")


def test_plate_cannot_be_changed() -> None:
    with pytest.raises(FrozenInstanceError):
        Plate("KA01AB1234").number = "MH02CD5678"


def test_cars_do_not_share_trips() -> None:
    first, second = RentalCar("Corolla", Plate("KA01")), RentalCar("Defender", Plate("MH02"))
    first.trips.append(120)
    assert second.trips == []


def test_move_to_updates_status_and_notifies() -> None:
    car, notifier = RentalCar("Corolla", Plate("KA01AB1234")), FakeNotifier()
    car.move_to(CarStatus.RENTED, notifier)
    assert car.status is CarStatus.RENTED
    assert notifier.messages == ["Corolla KA01AB1234 is now rented"]


def test_wrong_status_name_fails() -> None:
    with pytest.raises(AttributeError):
        CarStatus.RENTD
