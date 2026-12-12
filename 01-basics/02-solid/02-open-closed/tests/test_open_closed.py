import pytest
from after_open_closed import (
    Discount,
    LongTripDiscount,
    PriceCalculator,
    StudentDiscount,
    WeekendDiscount,
)
from before_open_closed import PriceCalculator as OldCalculator


def test_before_a_missing_discount_is_silent() -> None:
    assert OldCalculator().total(1000, "student") == 1000


@pytest.mark.parametrize(
    ("discount", "total"),
    [(WeekendDiscount(), 900), (LongTripDiscount(), 800), (StudentDiscount(), 850)],
)
def test_each_discount(discount: Discount, total: int) -> None:
    assert PriceCalculator().total(1000, discount) == total


def test_long_trip_never_goes_below_zero() -> None:
    assert PriceCalculator().total(150, LongTripDiscount()) == 0


def test_a_new_discount_needs_no_change() -> None:
    class HalfPrice(Discount):
        def amount(self, rent: int) -> int:
            return rent // 2

    assert PriceCalculator().total(1000, HalfPrice()) == 500


def test_a_discount_must_have_an_amount() -> None:
    class Empty(Discount):
        pass

    with pytest.raises(TypeError):
        Empty()
