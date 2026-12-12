from itertools import islice

import pytest
from iterator_advanced import (
    BookingApi,
    Countdown,
    Garage,
    all_bookings,
    remove_old,
    remove_old_wrong,
)


def test_an_iterator_is_used_up() -> None:
    days = Countdown(2)
    assert list(days) == [2, 1]
    assert list(days) == []
    with pytest.raises(StopIteration):
        next(days)


def test_only_the_needed_pages_are_read() -> None:
    api = BookingApi(total=1000)
    bookings = all_bookings(api)
    assert api.pages_read == 0
    assert list(islice(bookings, 3)) == [1, 2, 3]
    assert api.pages_read == 2


@pytest.mark.parametrize("total", [0, 1, 2, 5])
def test_every_booking_is_given_once(total: int) -> None:
    assert list(all_bookings(BookingApi(total))) == list(range(1, total + 1))


def test_each_order() -> None:
    garage = Garage([("Corolla", 500), ("Defender", 900), ("Swift", 400)])
    assert list(garage) == ["Corolla", "Defender", "Swift"]
    assert list(garage.by_price()) == ["Swift", "Corolla", "Defender"]
    assert list(garage.cheaper_than(600)) == ["Corolla", "Swift"]
    assert len(garage) == 3


def test_removing_during_a_loop_skips_items() -> None:
    wrong, right = [2010, 2011, 2020], [2010, 2011, 2020]
    remove_old_wrong(wrong)
    remove_old(right)
    assert wrong == [2011, 2020]
    assert right == [2020]
