import pytest
from liskov_substitution_advanced import (
    Bay,
    CarFinder,
    FixedBay,
    Insurance,
    Odometer,
    QuietFinder,
    RelaxedInsurance,
    ResettableOdometer,
    SortedFinder,
    SquareBay,
    StrictInsurance,
    TripMeter,
    check_insurance,
    count_cars,
    resize,
)


@pytest.mark.parametrize("insurance", [Insurance(), RelaxedInsurance()])
def test_safe_insurance_keeps_the_promise(insurance: Insurance) -> None:
    check_insurance(insurance)


def test_contract_check_catches_the_bad_child() -> None:
    with pytest.raises(AssertionError, match="refused days=1"):
        check_insurance(StrictInsurance())


@pytest.mark.parametrize("finder", [CarFinder(), SortedFinder()])
def test_safe_finders_always_return_a_list(finder: CarFinder) -> None:
    assert count_cars(finder, "Corolla") == 2
    assert count_cars(finder, "Swift") == 0


def test_sorted_finder_promises_more() -> None:
    assert SortedFinder().find("Corolla") == ["KA01", "KA02"]


def test_none_breaks_the_caller() -> None:
    with pytest.raises(TypeError):
        count_cars(QuietFinder(), "Swift")


def test_odometer_goes_back_only_in_the_bad_child() -> None:
    assert not hasattr(Odometer(), "reset")
    meter = ResettableOdometer()
    meter.add(100)
    meter.reset()
    assert meter.km == 0


def test_trip_meter_may_reset() -> None:
    meter = TripMeter()
    meter.add(100)
    meter.reset()
    assert meter.km == 0


def test_square_bay_is_not_a_safe_bay() -> None:
    assert resize(Bay(2, 4)) == 15
    assert resize(SquareBay(2)) == 25


def test_fixed_bay_returns_a_new_bay() -> None:
    bay = FixedBay.square(4)
    assert bay.widen(1) == FixedBay(5, 4)
    assert bay.area() == 16
