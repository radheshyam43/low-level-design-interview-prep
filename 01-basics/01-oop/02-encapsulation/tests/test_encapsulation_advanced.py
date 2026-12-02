import threading
from collections.abc import Callable

import pytest
from encapsulation_advanced import Bill, Dish, GiftCoupon, SimpleBill, Wallet


def funded(amount: int, daily_limit: int = 10_000) -> Wallet:
    wallet = Wallet(daily_limit)
    wallet.add_money(amount)
    return wallet


def run_together(*targets: Callable[[], None]) -> None:
    threads = [threading.Thread(target=target, daemon=True) for target in targets]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=5)
    assert not any(thread.is_alive() for thread in threads), "threads are stuck"


def test_limit_must_be_positive() -> None:
    with pytest.raises(ValueError, match="daily_limit must be positive"):
        Wallet(daily_limit=0)


def test_history_cannot_change_the_wallet() -> None:
    wallet = funded(100)
    assert wallet.history == (100,)
    assert isinstance(wallet.history, tuple)


@pytest.mark.parametrize("amount", [0, -1, 301, 501])
def test_failed_transfer_changes_nothing(amount: int) -> None:
    source, target = funded(500, daily_limit=300), Wallet()
    with pytest.raises(ValueError):
        source.transfer_to(target, amount)
    assert (source.balance, target.balance) == (500, 0)
    assert source.history == (500,)


def test_daily_limit_is_shared_by_pay_and_transfer() -> None:
    wallet = funded(500, daily_limit=300)
    wallet.transfer_to(Wallet(), 200)
    with pytest.raises(ValueError, match="Daily limit"):
        wallet.pay(101)
    wallet.pay(100)


def test_transfer_to_self_is_rejected() -> None:
    wallet = funded(100)
    with pytest.raises(ValueError):
        wallet.transfer_to(wallet, 10)


def test_threads_cannot_overspend() -> None:
    wallet = funded(1000)

    def spend() -> None:
        try:
            wallet.pay(100)
        except ValueError:
            pass

    run_together(*[spend] * 30)
    assert wallet.balance == 0
    assert wallet.history.count(-100) == 10


def test_opposite_transfers_do_not_deadlock() -> None:
    a, b = funded(1000), funded(1000)

    def send(source: Wallet, target: Wallet) -> None:
        for _ in range(500):
            source.transfer_to(target, 1)

    run_together(lambda: send(a, b), lambda: send(b, a))
    assert (a.balance, b.balance) == (1000, 1000)


def test_name_mangling_keeps_both_fields() -> None:
    coupon = GiftCoupon()
    assert coupon.parent_code() == "SAVE50"
    assert vars(coupon) == {"_Coupon__code": "SAVE50", "_GiftCoupon__code": "GIFT"}


def test_bill_total_follows_subtotal() -> None:
    bill = Bill(200)
    bill.subtotal = 400
    assert (bill.tax, bill.total) == (20, 420)


def test_bill_checks_subtotal_and_protects_total() -> None:
    with pytest.raises(ValueError):
        Bill(-1)
    with pytest.raises(AttributeError):
        Bill(200).total = 1


@pytest.mark.parametrize(("price", "servings"), [(0, 1), (80, 0)])
def test_one_rule_protects_both_fields(price: int, servings: int) -> None:
    with pytest.raises(ValueError):
        Dish(price, servings)


def test_handmade_property_reads_and_refuses_writes() -> None:
    bill = SimpleBill(200)
    assert bill.total == 205
    with pytest.raises(AttributeError):
        bill.total = 1


def test_wallet_id_is_unique_and_read_only() -> None:
    a, b = Wallet(), Wallet()
    assert a.id != b.id
    with pytest.raises(AttributeError):
        a.id = b.id
