import pytest
from open_closed_advanced import (
    AddedUp,
    BestOf,
    BookingDesk,
    BookingLog,
    LoyaltyPoints,
    PercentOff,
    city_discount,
    deposit,
    find_rule,
    first_ride,
    register,
    total,
)


def test_class_function_and_data_all_work() -> None:
    assert total(1000, PercentOff(10)) == 900
    assert total(1000, first_ride) == 900
    assert total(1000, city_discount("Delhi")) == 920


def test_best_of_and_added_up() -> None:
    assert total(1000, BestOf(PercentOff(15), first_ride)) == 850
    assert total(1000, AddedUp(PercentOff(15), first_ride)) == 750


def test_groups_handle_no_rules_and_too_many() -> None:
    assert total(1000, BestOf()) == 1000
    assert total(1000, AddedUp()) == 1000
    assert total(1000, AddedUp(PercentOff(80), PercentOff(80))) == 0


def test_registry_rejects_unknown_and_repeated_names() -> None:
    assert find_rule("student")(1000) == 150
    with pytest.raises(ValueError, match="Unknown discount"):
        find_rule("studnet")
    with pytest.raises(ValueError, match="already registered"):
        register("weekend")(first_ride)


def test_every_listener_is_told() -> None:
    points, log = LoyaltyPoints(), BookingLog()
    BookingDesk([points, log]).book("Corolla")
    assert (points.points, log.cars) == (10, ["Corolla"])


def test_deposit() -> None:
    assert (deposit(True), deposit(False)) == (1000, 3000)
