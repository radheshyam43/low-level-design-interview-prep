from copy import copy
from dataclasses import replace

import pytest
from python_for_lld_advanced import (
    Availability, Booking, BookingService, BookingStatus, MemoryRepository, Phone, PickupRequest, Timer,
)


def test_pickups_sort_by_priority_then_distance() -> None:
    first, second, third = PickupRequest(1, 2), PickupRequest(1, 8), PickupRequest(2, 1)
    assert sorted([third, second, first]) == [first, second, third]


def test_note_is_not_compared_and_checks_run_on_replace() -> None:
    assert PickupRequest(1, 2, "call on arrival") == PickupRequest(1, 2)
    with pytest.raises(ValueError):
        replace(PickupRequest(1, 2), km=0)


@pytest.mark.parametrize("number", ["12345", "90000000012", "90000abcde", "९०००००००००"])
def test_bad_phone_is_rejected(number: str) -> None:
    with pytest.raises(ValueError):
        Phone(number)


def test_phone_is_masked() -> None:
    assert Phone("9000000001").masked() == "******0001"


def test_every_status_has_rules_and_final_ones_stay_final() -> None:
    for status in BookingStatus:
        assert not BookingStatus.RETURNED.can_become(status)
        assert not BookingStatus.CANCELLED.can_become(status)
        assert not status.can_become(status)


def test_status_moves_only_through_move_to() -> None:
    booking = Booking(1)
    booking.move_to(BookingStatus.PICKED_UP)
    with pytest.raises(ValueError):
        booking.move_to(BookingStatus.BOOKED)
    with pytest.raises(AttributeError):
        booking.status = BookingStatus.RETURNED
    assert booking.status is BookingStatus.PICKED_UP


def test_service_with_memory_repository() -> None:
    bookings: MemoryRepository[Booking] = MemoryRepository()
    service = BookingService(bookings)
    service.book(7)
    service.cancel(7)
    booking = bookings.get(7)
    assert booking is not None and booking.status is BookingStatus.CANCELLED
    with pytest.raises(LookupError):
        service.cancel(8)
    with pytest.raises(ValueError):
        service.book(7)


def test_car_is_returned_only_after_failure() -> None:
    cars = Availability(1)
    with pytest.raises(RuntimeError):
        with cars.reserve():
            raise RuntimeError("payment failed")
    assert cars.count == 1
    with cars.reserve():
        pass
    assert cars.count == 0
    with pytest.raises(ValueError, match="No cars available"):
        with cars.reserve():
            pass


def test_timer_stops_after_error() -> None:
    timer = Timer()
    with pytest.raises(RuntimeError):
        with timer:
            raise RuntimeError
    assert timer.running is False


class CopyRepository(MemoryRepository[Booking]):
    """Returns copies, as a real database would."""

    def get(self, item_id: int) -> Booking | None:
        booking = super().get(item_id)
        return None if booking is None else copy(booking)


def test_cancel_is_saved() -> None:
    bookings = CopyRepository()
    service = BookingService(bookings)
    service.book(7)
    service.cancel(7)
    booking = bookings.get(7)
    assert booking is not None and booking.status is BookingStatus.CANCELLED


def test_save_needs_an_existing_item() -> None:
    with pytest.raises(LookupError):
        MemoryRepository[Booking]().save(Booking(1))
