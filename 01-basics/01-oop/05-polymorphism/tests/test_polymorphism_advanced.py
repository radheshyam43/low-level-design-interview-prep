from dataclasses import FrozenInstanceError

import pytest
from polymorphism_advanced import (
    AppChannel, DistanceFee, FlatCoupon, Fleet, Money, SmsChannel, final_price, notify, to_json,
    total_fee,
)


def test_duck_typing() -> None:
    assert notify([SmsChannel(), AppChannel()], "Hi") == ["SMS: Hi", "App: Hi"]
    with pytest.raises(AttributeError):
        notify(["email"], "Hi")


def test_money_operators() -> None:
    assert Money(80) + Money(30) == Money(110)
    assert sum([Money(80), Money(30)]) == Money(110)
    assert Money(80) > Money(30) and Money(30) <= Money(30)
    assert Money(80) != 80
    assert len({Money(80), Money(80)}) == 1


def test_money_rejects_plain_numbers() -> None:
    with pytest.raises(TypeError):
        Money(80) + 5
    with pytest.raises(TypeError):
        5 + Money(80)


def test_money_cannot_be_changed() -> None:
    with pytest.raises(FrozenInstanceError):
        Money(80).units = 90


def test_currencies_do_not_mix() -> None:
    rupees, dollars = Money(100), Money(100, "USD")
    assert rupees != dollars
    assert sum([dollars, dollars]) == Money(200, "USD")
    with pytest.raises(ValueError):
        rupees + dollars
    with pytest.raises(ValueError):
        rupees < dollars


def test_fleet_works_with_builtins() -> None:
    rates = {"Swift": 1000}
    fleet = Fleet(rates)
    rates["Defender"] = 1800
    assert len(fleet) == 1
    assert "Swift" in fleet and "Defender" not in fleet
    assert list(fleet) == ["Swift"] and fleet["Swift"] == 1000


def test_any_callable_can_be_a_fee() -> None:
    assert total_fee([1, 5], DistanceFee(10, 20)) == 70
    assert total_fee([1, 5], lambda km: 15) == 30


def test_singledispatch_picks_the_closest_type() -> None:
    assert to_json([1, True, [2]]) == "[1, true, [2]]"
    with pytest.raises(TypeError):
        to_json(3.5)


def test_null_object() -> None:
    assert final_price(400) == 400
    assert final_price(400, FlatCoupon(50)) == 350
    assert final_price(30, FlatCoupon(50)) == 0
