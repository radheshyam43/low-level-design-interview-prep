import threading

import after_producer_consumer_and_resource_locking as after
import before_producer_consumer_and_resource_locking as before
import pytest


def test_before_one_car_twice_and_one_never(monkeypatch: pytest.MonkeyPatch) -> None:
    # both workers choose a car before either one removes it
    meet = threading.Barrier(2)
    monkeypatch.setattr(before, "wash", lambda car: meet.wait(timeout=5))
    dirty = ["Corolla", "Defender"]
    assert before.two_workers(dirty) == ["Corolla", "Corolla"]
    assert dirty == []


@pytest.mark.parametrize("workers", [1, 2, 8])
def test_after_each_car_is_washed_once(monkeypatch: pytest.MonkeyPatch, workers: int) -> None:
    monkeypatch.setattr(after, "wash", lambda car: None)
    cars = [f"car {n:03}" for n in range(200)]
    assert sorted(after.wash_all(cars, workers)) == cars


def test_after_no_cars_means_no_waiting() -> None:
    assert after.wash_all([]) == []


def test_after_two_cars_are_washed_at_the_same_time(monkeypatch: pytest.MonkeyPatch) -> None:
    meet = threading.Barrier(2)  # continues only if two workers wash together
    monkeypatch.setattr(after, "wash", lambda car: meet.wait(timeout=5))
    assert len(after.wash_all(["Corolla", "Defender"])) == 2
