import pytest
from after_inheritance import Car, ElectricCar, PetrolCar


def test_petrol_car_reuses_describe_and_has_its_own_range() -> None:
    car = PetrolCar("Toyota", "Corolla")
    assert car.describe() == "Toyota Corolla is ready to rent"
    assert car.range_km(40) == 240


def test_electric_car_extends_describe_with_super() -> None:
    assert ElectricCar("Tata", "Nexon EV").describe() == "Tata Nexon EV is ready to rent (electric)"


def test_electric_car_overrides_range() -> None:
    assert ElectricCar("Tata", "Nexon EV").range_km(40) == 160


def test_both_are_cars() -> None:
    assert isinstance(PetrolCar("Toyota", "Corolla"), Car)
    assert isinstance(ElectricCar("Tata", "Nexon EV"), Car)


def test_car_itself_cannot_be_created() -> None:
    with pytest.raises(TypeError):
        Car("Toyota", "Corolla")


def test_a_new_kind_of_car_must_write_its_own_range() -> None:
    class DieselCar(Car):
        pass

    with pytest.raises(TypeError):
        DieselCar("Mahindra", "Thar")
