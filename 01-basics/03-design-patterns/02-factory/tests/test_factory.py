import after_factory as after
import before_factory as before
import pytest


def test_before_quote_misses_the_electric_car() -> None:
    assert before.book("electric", 2) == "Booked for 1400"
    with pytest.raises(ValueError):
        before.quote("electric", 2)


@pytest.mark.parametrize("kind", after.CARS)
def test_after_book_and_quote_know_the_same_cars(kind: str) -> None:
    assert after.book(kind, 2) == f"Booked for {after.quote(kind, 2)}"


def test_factory_creates_the_right_class() -> None:
    assert isinstance(after.create_car("suv"), after.Suv)


def test_each_call_gives_a_new_car() -> None:
    assert after.create_car("suv") is not after.create_car("suv")


def test_unknown_kind_is_an_error() -> None:
    with pytest.raises(ValueError, match="Unknown car: boat"):
        after.create_car("boat")
