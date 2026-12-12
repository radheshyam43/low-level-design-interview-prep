import pytest
from factory_advanced import (
    Booking,
    CityBranch,
    MountainBranch,
    Vehicle,
    make,
)


def test_each_branch_creates_its_own_car() -> None:
    assert MountainBranch().hand_over().endswith("4x4 with snow tyres")
    assert CityBranch().hand_over().endswith("small hatchback")


def test_named_constructors() -> None:
    assert Booking.from_text("Corolla, 3") == Booking("Corolla", 3)
    assert Booking.weekend("Defender") == Booking("Defender", 2)


def test_classmethod_returns_the_child_type() -> None:
    class VipBooking(Booking):
        pass

    assert isinstance(VipBooking.weekend("Corolla"), VipBooking)


def test_error_lists_the_allowed_kinds() -> None:
    assert make("electric").charger_included
    with pytest.raises(ValueError, match="electric, family"):
        make("boat")


def test_a_kind_can_be_registered_once() -> None:
    assert set(Vehicle.kinds) == {"scooter", "van"}
    with pytest.raises(ValueError, match="already registered"):

        class AnotherVan(Vehicle, kind="van"):
            pass
