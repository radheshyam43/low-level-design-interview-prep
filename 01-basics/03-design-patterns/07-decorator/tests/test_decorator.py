import after_decorator as after
import before_decorator as before
import pytest


def test_before_a_new_price_misses_the_other_classes(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(before.RentalWithGps, "cost", lambda self: 1200)
    assert before.RentalWithGpsAndSeat().cost() == 1250  # still the old GPS price


def test_after_extras_add_up() -> None:
    rental = after.ChildSeat(after.Gps(after.BasicRental("Corolla", 1000)))
    assert rental.cost() == 1250
    assert rental.label() == "Corolla + GPS + child seat"


def test_the_same_extra_twice() -> None:
    rental = after.ChildSeat(after.ChildSeat(after.BasicRental("Corolla", 1000)))
    assert rental.cost() == 1300


def test_the_inner_rental_does_not_change() -> None:
    basic = after.BasicRental("Corolla", 1000)
    after.Gps(basic)
    assert basic.cost() == 1000
