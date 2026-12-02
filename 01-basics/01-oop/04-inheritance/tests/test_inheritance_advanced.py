import pytest
from inheritance_advanced import (
    BatteryCar, BodyType, CountingGarage, FuelCar, FullStep, Garage, Hatchback, Log, LuxurySuv,
    RatedCar, Report, RegistryMeta, SafeCounter, Step, drive_all,
)


def test_each_level_extends_the_one_above() -> None:
    car = LuxurySuv("Defender", 7)
    assert (car.model, car.seats) == ("Defender", 7)
    assert car.rent(10) == 30000


def test_diamond_runs_each_class_once() -> None:
    assert FullStep().run() == ["log", "sms", "step"]
    assert Log().run() == ["log", "step"]


def test_inconsistent_order_is_rejected() -> None:
    with pytest.raises(TypeError):
        type("Broken", (Step, Log), {})


def test_mixins_add_abilities() -> None:
    car = RatedCar("Corolla")
    car.rate(5)
    assert car.to_dict() == {"model": "Corolla", "ratings": [5]}


def test_registry() -> None:
    assert isinstance(BodyType.create("hatchback"), Hatchback)
    with pytest.raises(ValueError, match="Unknown"):
        BodyType.create("rocket")
    with pytest.raises(ValueError, match="already"):
        type("OtherHatchback", (BodyType,), {}, kind="hatchback")


def test_metaclass_registers_only_children() -> None:
    assert type(Report) is RegistryMeta
    assert RegistryMeta.names == ["FuelReport"]


def test_every_car_can_drive() -> None:
    assert drive_all([FuelCar(), BatteryCar()]) == ["Driving", "Driving"]


def test_fragile_base_and_composition_fix() -> None:
    broken, safe = CountingGarage(), SafeCounter(Garage())
    broken.add_all(["Corolla", "Defender"])
    safe.add_all(["Corolla", "Defender"])
    assert (broken.count, safe.count) == (4, 2)
