import threading

import pytest
from state_advanced import (
    NEXT,
    Rental,
    SafeBooking,
    Status,
    from_row,
    next_status,
    to_row,
)


def test_only_the_moves_in_the_table_work() -> None:
    for status in Status:
        for action in ("pick up", "cancel", "give back"):
            if (status, action) in NEXT:
                assert next_status(status, action) is NEXT[status, action]
            else:
                with pytest.raises(ValueError, match=status.value):
                    next_status(status, action)


def test_each_state_has_its_own_money_rules() -> None:
    rental = Rental(paid=1500)
    assert (rental.refund(), rental.late_fee(2)) == (1500, 0)
    rental.start()
    assert (rental.refund(), rental.late_fee(2)) == (0, 200)
    with pytest.raises(ValueError, match="on the road"):
        rental.start()


@pytest.mark.parametrize("status", list(Status))
def test_save_and_load(status: Status) -> None:
    assert from_row(to_row(7, status)) is status


def test_unknown_status_is_refused() -> None:
    with pytest.raises(ValueError):
        from_row({"id": 8, "status": "flying"})


def test_only_one_thread_can_cancel() -> None:
    booking = SafeBooking()
    worked: list[int] = []

    def cancel() -> None:
        try:
            booking.do("cancel")
            worked.append(1)
        except ValueError:
            pass

    threads = [threading.Thread(target=cancel) for _ in range(20)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert len(worked) == 1
    assert booking.status is Status.CANCELLED
