import pytest
from after_encapsulation import Car


def test_drive_updates_both_meters() -> None:
    car = Car("Corolla")
    car.drive(120)
    assert (car.km, car.trip_km) == (120, 120)


def test_reset_trip_keeps_the_odometer() -> None:
    car = Car("Corolla")
    car.drive(120)
    car.reset_trip()
    car.drive(30)
    assert (car.km, car.trip_km) == (150, 30)


@pytest.mark.parametrize("km", [0, -500])
def test_km_must_be_positive(km: int) -> None:
    car = Car("Corolla")
    with pytest.raises(ValueError):
        car.drive(km)
    assert car.km == 0


def test_odometer_cannot_be_assigned() -> None:
    with pytest.raises(AttributeError):
        Car("Corolla").km = 5_000
