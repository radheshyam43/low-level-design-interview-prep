import threading

import pytest
from race_conditions_and_locks_advanced import (
    CarWash,
    HoldableCar,
    KmCounter,
    Wallet,
    book,
    change_price,
    new_database,
    run_together,
)


def test_unsafe_counter_loses_an_update() -> None:
    counter, meet = KmCounter(), threading.Barrier(2)
    run_together(*[lambda: counter.add_unsafe(100, lambda: meet.wait(timeout=5))] * 2)
    assert counter.total == 100


def test_safe_counter_keeps_every_update() -> None:
    counter = KmCounter()

    def add_many() -> None:
        for _ in range(1000):
            counter.add(1)

    run_together(*[add_many] * 8)
    assert counter.total == 8000


def test_a_wallet_is_never_overdrawn() -> None:
    wallet, results = Wallet(1000), []
    run_together(*[lambda: results.append(wallet.pay_with_fee(90, fee=10))] * 20)
    assert results.count(True) == 10
    assert wallet.pay(1) is False


def test_failed_payment_frees_the_car() -> None:
    car = HoldableCar()

    def refused() -> None:
        assert car.status == "held"  # and reading it does not hang
        raise ConnectionError

    with pytest.raises(ConnectionError):
        car.book(refused)
    assert car.status == "free"
    assert car.book(lambda: None)
    assert car.status == "booked"


def test_a_held_car_cannot_be_booked() -> None:
    car, second = HoldableCar(), []
    car.book(lambda: second.append(car.book(lambda: None)))
    assert second == [False]


def test_only_two_cars_are_washed_at_once() -> None:
    wash, meet = CarWash(bays=2), threading.Barrier(2)
    run_together(*[lambda: wash.wash(lambda: meet.wait(timeout=5))] * 6)
    assert wash.most_inside == 2


def test_a_failed_wash_leaves_the_bay() -> None:
    wash = CarWash(bays=1)

    def broken() -> None:
        raise RuntimeError("no water")

    for _ in range(3):
        with pytest.raises(RuntimeError):
            wash.wash(broken)
    wash.wash(lambda: None)
    assert wash.most_inside == 1


def test_the_database_lets_one_customer_book() -> None:
    db = new_database()
    assert book(db, "Defender", "Asha")
    assert not book(db, "Defender", "Ravi")
    assert db.execute("SELECT booked_by FROM car").fetchone() == ("Asha",)


def test_an_old_version_cannot_overwrite() -> None:
    db = new_database()
    assert change_price(db, "Defender", 950, version_read=1)
    assert not change_price(db, "Defender", 800, version_read=1)
    assert change_price(db, "Defender", 800, version_read=2)
