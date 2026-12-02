from datetime import datetime

import pytest
from composition_advanced import (
    BookingLine, Branch, BranchPickup, Car, CarRate, DoorDelivery, Engine, FullInsurance, Kit,
    Mechanic, NoInsurance, Part, Rental, RoadTrip, Workshop,
)


@pytest.mark.parametrize(
    ("handover", "insurance", "total"),
    [
        (DoorDelivery(), FullInsurance(), 4800), (DoorDelivery(), NoInsurance(), 4500),
        (BranchPickup(), FullInsurance(), 4300), (BranchPickup(), NoInsurance(), 4000),
    ],
)
def test_parts_combine_freely(handover: object, insurance: object, total: int) -> None:
    assert Rental(4000, handover, insurance).total() == total


def test_delegation() -> None:
    assert RoadTrip(Car(Engine("petrol", 6)), 150).km_left(40) == 90


@pytest.mark.parametrize(("hour", "is_open"), [(8, False), (9, True), (21, True), (22, False)])
def test_branch_hours(hour: int, is_open: bool) -> None:
    assert Branch(9, 22, now=lambda: datetime(2026, 1, 1, hour)).is_open() is is_open


def test_ownership() -> None:
    team = [Mechanic("Meera")]
    first, second = Workshop(team), Workshop(team)
    team.clear()
    first.add_job("Corolla")
    assert first.mechanics == second.mechanics and len(first.mechanics) == 1
    assert (first.jobs, second.jobs) == (("Corolla",), ())


def test_old_booking_keeps_old_rate() -> None:
    corolla = CarRate("Corolla", 1000)
    line = BookingLine.from_rate(corolla, 2)
    corolla.daily_rate = 1200
    assert line.total() == 2000


def test_kit_inside_kit() -> None:
    oil_change = Kit([Part(800), Part(300)], discount=100)
    assert Kit([oil_change, oil_change, Part(500)]).price() == 2500
    assert Kit([Part(100)], discount=200).price() == 0
