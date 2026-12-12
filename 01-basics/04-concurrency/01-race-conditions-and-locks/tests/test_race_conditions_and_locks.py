import threading

import after_race_conditions_and_locks as after
import before_race_conditions_and_locks as before
import pytest


def test_before_both_customers_get_the_car(monkeypatch: pytest.MonkeyPatch) -> None:
    # both threads must reach the payment before either one continues
    meet = threading.Barrier(2)
    monkeypatch.setattr(before, "take_payment", lambda: meet.wait(timeout=5))
    results = before.book_together(before.Car(), ["Asha", "Ravi"])
    assert results == {"Asha": True, "Ravi": True}


def test_after_exactly_one_of_many_gets_the_car(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(after, "take_payment", lambda: None)
    for _ in range(50):
        car = after.Car()
        results = after.book_together(car, [f"customer {n}" for n in range(8)])
        winners = [name for name, booked in results.items() if booked]
        assert winners == [car.booked_by]


def test_nobody_waits_for_another_payment(monkeypatch: pytest.MonkeyPatch) -> None:
    car = after.Car()
    answer_during_payment: list[bool] = []

    def pay() -> None:
        # would hang if book() still held the lock here
        other = threading.Thread(target=lambda: answer_during_payment.append(car.book("Ravi")))
        other.start()
        other.join(timeout=5)

    monkeypatch.setattr(after, "take_payment", pay)
    assert car.book("Asha")
    assert answer_during_payment == [False]
