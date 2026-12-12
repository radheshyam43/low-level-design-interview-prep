import pytest
from facade_advanced import CustomerDesk, LostKeys, PickupDesk, SafePickupDesk, WorkshopDesk


class FakePayments:
    def __init__(self) -> None:
        self.log: list[int] = []

    def charge(self, amount: int) -> None:
        self.log.append(amount)

    def give_back(self, amount: int) -> None:
        self.log.append(-amount)


class FakeKeys:
    def __init__(self) -> None:
        self.given: list[str] = []

    def hand_over(self, car: str) -> None:
        self.given.append(car)


@pytest.mark.parametrize("desk", [PickupDesk, SafePickupDesk])
def test_pick_up_charges_and_gives_the_keys(desk: type[PickupDesk]) -> None:
    payments, keys = FakePayments(), FakeKeys()
    desk(payments, keys).pick_up("Corolla", 1500)
    assert (payments.log, keys.given) == ([1500], ["Corolla"])


def test_money_is_returned_when_the_keys_are_lost() -> None:
    payments = FakePayments()
    with pytest.raises(LookupError):
        SafePickupDesk(payments, LostKeys()).pick_up("Corolla", 1500)
    assert payments.log == [1500, -1500]


def test_small_facades() -> None:
    assert CustomerDesk().search("Delhi") == []
    assert WorkshopDesk(lambda: []).service_list() == "nothing today"
