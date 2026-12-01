from datetime import datetime

import pytest
from composition_advanced import (
    BillLine, Combo, Cook, Delivery, Dish, GiftWrap, Kitchen, MenuDish, NoWrap, Order, Partner,
    Pickup, Shop, Trip, Vehicle,
)


@pytest.mark.parametrize(
    ("mode", "wrap", "total"),
    [
        (Delivery(), GiftWrap(), 265), (Delivery(), NoWrap(), 240),
        (Pickup(), GiftWrap(), 225), (Pickup(), NoWrap(), 200),
    ],
)
def test_parts_combine_freely(mode: object, wrap: object, total: int) -> None:
    assert Order(200, mode, wrap).total() == total


def test_delegation() -> None:
    assert Trip(Partner(Vehicle("cycle", 6)), 15).arrival_time(4) == 39


@pytest.mark.parametrize(("hour", "is_open"), [(8, False), (9, True), (21, True), (22, False)])
def test_shop_hours(hour: int, is_open: bool) -> None:
    assert Shop(9, 22, now=lambda: datetime(2026, 1, 1, hour)).is_open() is is_open


def test_ownership() -> None:
    team = [Cook("Meera")]
    first, second = Kitchen(team), Kitchen(team)
    team.clear()
    first.add_ticket("Dosa")
    assert first.cooks == second.cooks and len(first.cooks) == 1
    assert (first.tickets, second.tickets) == (("Dosa",), ())


def test_old_bill_keeps_old_price() -> None:
    dosa = MenuDish("Dosa", 80)
    line = BillLine.from_dish(dosa, 2)
    dosa.price = 100
    assert line.total() == 160


def test_combo_inside_combo() -> None:
    breakfast = Combo([Dish(80), Dish(30)], discount=10)
    assert Combo([breakfast, breakfast, Dish(50)]).price() == 250
    assert Combo([Dish(10)], discount=20).price() == 0
