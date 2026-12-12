from functools import partial

import pytest
from strategy_advanced import (
    CARS,
    PerKm,
    Rental,
    Trip,
    best_plan,
    cheapest,
    nearest,
    per_day,
    suggest,
)


def test_functions_choose_different_cars() -> None:
    assert suggest(CARS, cheapest) == "Swift"
    assert suggest(CARS, nearest) == "Defender"


@pytest.mark.parametrize(("km", "price"), [(50, 0), (100, 0), (150, 750)])
def test_free_km(km: int, price: int) -> None:
    assert PerKm(15, free_km=100)(Trip(days=1, km=km)) == price


def test_best_plan_depends_on_the_trip() -> None:
    plans = {"per km": PerKm(12), "per day": partial(per_day, rate=500)}
    assert best_plan(Trip(days=3, km=50), plans) == ("per km", 600)
    assert best_plan(Trip(days=1, km=200), plans) == ("per day", 500)


def test_best_plan_needs_a_plan() -> None:
    with pytest.raises(ValueError):
        best_plan(Trip(days=1, km=1), {})


def test_plan_can_be_swapped() -> None:
    rental = Rental(PerKm(12))
    rental.plan = partial(per_day, rate=500)
    assert rental.bill(Trip(days=2, km=999)) == 1000
