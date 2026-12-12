import after_state as after
import before_state as before
import pytest

ACTIONS = ["pick_up", "cancel", "give_back"]


def test_before_a_car_on_the_road_can_be_cancelled() -> None:
    booking = before.Booking()
    booking.pick_up()
    assert booking.cancel() == "full refund"


@pytest.mark.parametrize(
    ("steps", "status", "allowed"),
    [
        ([], "booked", {"pick_up", "cancel"}),
        (["pick_up"], "picked up", {"give_back"}),
        (["pick_up", "give_back"], "returned", set()),
        (["cancel"], "cancelled", set()),
    ],
)
def test_after_each_state_allows_only_its_actions(
    steps: list[str], status: str, allowed: set[str]
) -> None:
    for action in ACTIONS:
        booking = after.Booking()
        for step in steps:
            getattr(booking, step)()
        assert booking.status == status
        if action in allowed:
            getattr(booking, action)()
            assert booking.status != status
        else:
            with pytest.raises(ValueError, match=status):
                getattr(booking, action)()
            assert booking.status == status
