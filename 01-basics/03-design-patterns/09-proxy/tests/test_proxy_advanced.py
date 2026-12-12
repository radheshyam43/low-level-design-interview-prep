import pytest
from proxy_advanced import (
    Car,
    CountingProxy,
    Fleet,
    FuelPrices,
    GuardedFleet,
    RememberedPrices,
    Staff,
)


def test_only_a_manager_may_sell() -> None:
    fleet = Fleet(["Corolla", "Defender"])
    with pytest.raises(PermissionError, match="Ravi"):
        GuardedFleet(fleet, Staff("Ravi")).sell("Corolla")
    assert fleet.cars() == ("Corolla", "Defender")
    GuardedFleet(fleet, Staff("Asha", is_manager=True)).sell("Corolla")
    assert GuardedFleet(fleet, Staff("Ravi")).cars() == ("Defender",)


def test_prices_are_remembered_until_the_limit() -> None:
    clock, real = [0.0], FuelPrices()
    prices = RememberedPrices(real, seconds=60, now=lambda: clock[0])
    prices.today("Pune")
    clock[0] = 59.0
    prices.today("Pune")
    assert real.calls == 1
    prices.today("Mumbai")
    assert real.calls == 2
    clock[0] = 60.0
    prices.today("Pune")
    assert real.calls == 3


def test_cached_property_runs_once() -> None:
    car = Car("Corolla")
    assert car.loads == 0
    assert car.photo is car.photo
    assert car.loads == 1


def test_counting_proxy_passes_names_on() -> None:
    fleet = CountingProxy(Fleet(["Corolla"]))
    assert fleet.cars() == ("Corolla",)
    assert fleet.used == {"cars": 1}
    with pytest.raises(AttributeError):
        fleet.fly()
    assert fleet.used == {"cars": 1}
