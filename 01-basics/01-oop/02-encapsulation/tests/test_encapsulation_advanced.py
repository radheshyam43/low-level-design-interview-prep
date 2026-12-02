import threading
from collections.abc import Callable

import pytest
from encapsulation_advanced import CarSpec, FuelCard, RentalBill, SimpleRentalBill, SmartKeyFob


def funded(amount: int, daily_limit: int = 10_000) -> FuelCard:
    card = FuelCard(daily_limit)
    card.top_up(amount)
    return card


def run_together(*targets: Callable[[], None]) -> None:
    threads = [threading.Thread(target=target, daemon=True) for target in targets]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=5)
    assert not any(thread.is_alive() for thread in threads), "threads are stuck"


def test_limit_must_be_positive() -> None:
    with pytest.raises(ValueError, match="daily_limit must be positive"):
        FuelCard(daily_limit=0)


def test_history_cannot_change_the_card() -> None:
    card = funded(100)
    assert card.history == (100,)
    assert isinstance(card.history, tuple)


@pytest.mark.parametrize("amount", [0, -1, 301, 501])
def test_failed_transfer_changes_nothing(amount: int) -> None:
    source, target = funded(500, daily_limit=300), FuelCard()
    with pytest.raises(ValueError):
        source.transfer_to(target, amount)
    assert (source.balance, target.balance) == (500, 0)
    assert source.history == (500,)


def test_daily_limit_is_shared_by_pay_and_transfer() -> None:
    card = funded(500, daily_limit=300)
    card.transfer_to(FuelCard(), 200)
    with pytest.raises(ValueError, match="Daily limit"):
        card.pay(101)
    card.pay(100)


def test_transfer_to_self_is_rejected() -> None:
    card = funded(100)
    with pytest.raises(ValueError):
        card.transfer_to(card, 10)


def test_threads_cannot_overspend() -> None:
    card = funded(1000)

    def spend() -> None:
        try:
            card.pay(100)
        except ValueError:
            pass

    run_together(*[spend] * 30)
    assert card.balance == 0
    assert card.history.count(-100) == 10


def test_opposite_transfers_do_not_deadlock() -> None:
    a, b = funded(1000), funded(1000)

    def send(source: FuelCard, target: FuelCard) -> None:
        for _ in range(500):
            source.transfer_to(target, 1)

    run_together(lambda: send(a, b), lambda: send(b, a))
    assert (a.balance, b.balance) == (1000, 1000)


def test_name_mangling_keeps_both_fields() -> None:
    fob = SmartKeyFob()
    assert fob.parent_code() == "KEY-1234"
    assert vars(fob) == {"_KeyFob__code": "KEY-1234", "_SmartKeyFob__code": "SMART-99"}


def test_bill_total_follows_rent() -> None:
    bill = RentalBill(200)
    bill.rent = 400
    assert (bill.tax, bill.total) == (20, 420)


def test_bill_checks_rent_and_protects_total() -> None:
    with pytest.raises(ValueError):
        RentalBill(-1)
    with pytest.raises(AttributeError):
        RentalBill(200).total = 1


@pytest.mark.parametrize(("seats", "tank_litres"), [(0, 40), (5, 0)])
def test_one_rule_protects_both_fields(seats: int, tank_litres: int) -> None:
    with pytest.raises(ValueError):
        CarSpec(seats, tank_litres)


def test_handmade_property_reads_and_refuses_writes() -> None:
    bill = SimpleRentalBill(200)
    assert bill.total == 205
    with pytest.raises(AttributeError):
        bill.total = 1


def test_card_id_is_unique_and_read_only() -> None:
    a, b = FuelCard(), FuelCard()
    assert a.id != b.id
    with pytest.raises(AttributeError):
        a.id = b.id
