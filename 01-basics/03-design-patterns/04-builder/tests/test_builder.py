import after_builder as after
import before_builder as before
import pytest


def test_before_a_tick_lands_in_the_wrong_box() -> None:
    booking = before.Booking("Corolla", 3, True, False, False)  # meant: gps
    assert (booking.gps, booking.child_seat) == (False, True)


def test_after_only_the_chosen_parts_are_on() -> None:
    booking = after.BookingBuilder("Corolla").for_days(3).with_gps().build()
    assert booking == after.Booking("Corolla", 3, gps=True, child_seat=False, driver=False)


def test_the_order_of_steps_does_not_matter() -> None:
    one = after.BookingBuilder("Corolla").with_driver().with_child_seat().for_days(2).build()
    two = after.BookingBuilder("Corolla").for_days(2).with_child_seat().with_driver().build()
    assert one == two


@pytest.mark.parametrize("days", [0, -1])
def test_build_checks_the_days(days: int) -> None:
    with pytest.raises(ValueError, match="at least 1 day"):
        after.BookingBuilder("Corolla").for_days(days).build()
