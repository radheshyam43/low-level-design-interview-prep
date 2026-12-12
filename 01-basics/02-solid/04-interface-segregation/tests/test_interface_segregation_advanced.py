import pytest
from interface_segregation_advanced import (
    Car,
    Fleet,
    LoggingGate,
    Van,
    add_if_missing,
    buy_car,
    let_car_out,
    service_is_due,
    show_on_website,
    trip_cost,
)


@pytest.mark.parametrize(("km", "due"), [(9_999, False), (10_000, True)])
def test_service_needs_only_km(km: int, due: bool) -> None:
    assert service_is_due(Van(km)) is due
    assert service_is_due(Car("Corolla", km, price_per_day=500)) is due


def test_website_reads_what_the_admin_adds() -> None:
    fleet = Fleet()
    assert show_on_website(fleet) == "No cars today"
    buy_car(fleet, "Corolla")
    assert show_on_website(fleet) == "Corolla"


def test_add_if_missing_adds_once() -> None:
    fleet = Fleet()
    assert add_if_missing(fleet, "Corolla") is True
    assert add_if_missing(fleet, "Corolla") is False
    assert fleet.available() == ("Corolla",)


def test_a_small_fake_replaces_the_big_library() -> None:
    class TenKm:
        def distance_km(self, start: str, end: str) -> int:
            return 10

    assert trip_cost(TenKm(), "Pune", "Mumbai") == 120


def test_gate_is_opened_then_closed() -> None:
    gate = LoggingGate()
    let_car_out(gate)
    assert gate.log == ["open", "close"]
