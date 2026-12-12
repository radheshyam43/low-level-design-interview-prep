import after_facade as after
import before_facade as before
import pytest


def test_before_the_app_returns_too_much() -> None:
    assert before.front_desk(5, damaged=True) == 2500
    assert before.mobile_app(5, damaged=True) == 4500


@pytest.mark.parametrize(
    ("litres", "damaged", "refund"),
    [(0, False, 5000), (5, False, 4500), (5, True, 2500), (40, True, 0)],
)
def test_after_both_callers_agree(litres: int, damaged: bool, refund: int) -> None:
    car = after.Car(litres, damaged)
    assert after.front_desk(car) == after.mobile_app(car) == refund


def test_a_part_can_still_be_used_alone() -> None:
    assert after.FuelCheck().charge(after.Car(3, damaged=False)) == 300
