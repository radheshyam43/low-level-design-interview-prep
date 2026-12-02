from after_composition import Car, Engine
from relationships import Car as OwnedCar
from relationships import Customer, Garage, ServiceCenter


def test_swapping_engine_keeps_the_car() -> None:
    corolla = Car("Corolla", Engine("petrol", 6))
    corolla.km = 45_000
    assert corolla.range_km(40) == 240
    corolla.swap_engine(Engine("electric", 4))
    assert corolla.range_km(40) == 160
    assert corolla.km == 45_000


def test_car_owns_its_wheels() -> None:
    first, second = OwnedCar("Corolla", Customer("Asha")), OwnedCar("Defender", Customer("Ravi"))
    assert first.service_report(ServiceCenter()) == ["* 16 inch wheel checked"] * 4
    assert first.wheels[0] is not second.wheels[0]


def test_car_exists_without_the_garage() -> None:
    car = OwnedCar("Corolla", Customer("Asha"))
    garage = Garage([car])
    del garage
    assert car.model == "Corolla"
