import pytest
from after_polymorphism import Car, ElectricCar, Suv, cheapest


@pytest.mark.parametrize(
    ("car", "expected"), [(Car("Swift"), 3000), (Suv("Defender"), 5400), (ElectricCar("Nexon EV"), 3800)]
)
def test_same_call_gives_each_cars_own_price(car: Car, expected: int) -> None:
    assert car.rent_cost(3) == expected


def test_cheapest_depends_on_days() -> None:
    swift, defender, nexon = Car("Swift"), Suv("Defender"), ElectricCar("Nexon EV")
    assert cheapest([swift, defender, nexon], 2) is swift
    assert cheapest([swift, defender, nexon], 10) is nexon


def test_no_cars() -> None:
    with pytest.raises(ValueError):
        cheapest([], 3)


def test_new_car_type_needs_no_change_in_cheapest() -> None:
    class FestivalDeal(Car):
        def rent_cost(self, days: int) -> int:
            return days * 500

    deal = FestivalDeal("Swift")
    assert cheapest([Car("Swift"), deal], 3) is deal
