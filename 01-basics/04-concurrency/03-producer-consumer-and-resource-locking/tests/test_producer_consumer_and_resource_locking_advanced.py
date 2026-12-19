import threading
from queue import Queue

import pytest
from producer_consumer_and_resource_locking_advanced import (
    Holds,
    Pool,
    SmallQueue,
    Workshop,
    accept,
)


def test_a_full_yard_says_no() -> None:
    yard: Queue[str] = Queue(maxsize=1)
    assert accept(yard, "Corolla").endswith("accepted")
    assert "full" in accept(yard, "Swift")
    yard.get()
    assert accept(yard, "Swift").endswith("accepted")


def test_one_worker_survives_every_error() -> None:
    done: list[str] = []

    def wash(car: str) -> None:
        if car.startswith("bad"):
            raise ValueError("no key")
        done.append(car)

    workshop = Workshop(wash, workers=1)
    for car in ["bad 1", "bad 2", "Corolla"]:
        workshop.add(car)
    assert workshop.wait() == ["bad 1: no key", "bad 2: no key"]
    assert done == ["Corolla"]


def test_close_finishes_the_waiting_cars_and_stops_the_workers() -> None:
    done: Queue[str] = Queue()
    workshop = Workshop(done.put, workers=2)
    cars = [f"car {n}" for n in range(10)]
    for car in cars:
        workshop.add(car)
    workshop.close()
    assert sorted(done.get_nowait() for _ in cars) == cars
    assert not any(thread.is_alive() for thread in workshop._threads)
    workshop.close()  # closing twice is fine
    assert workshop.wait() == []
    with pytest.raises(RuntimeError):
        workshop.add("Defender")


def test_small_queue_loses_nothing() -> None:
    queue, received, lock = SmallQueue(limit=2), [], threading.Lock()

    def produce(start: int) -> None:
        for n in range(start, start + 100):
            queue.put(f"{n:03}")

    def consume() -> None:
        for _ in range(100):
            item = queue.get()
            with lock:
                received.append(item)

    threads = [threading.Thread(target=produce, args=(s,), daemon=True) for s in (0, 100)]
    threads += [threading.Thread(target=consume, daemon=True) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=10)
    assert sorted(received) == [f"{n:03}" for n in range(200)]


def test_small_queue_needs_a_limit() -> None:
    with pytest.raises(ValueError):
        SmallQueue(limit=0)


def test_small_queue_waits_when_full() -> None:
    queue = SmallQueue(limit=1)
    queue.put("Corolla")
    second = threading.Thread(target=queue.put, args=("Swift",), daemon=True)
    second.start()
    second.join(timeout=0.05)
    assert second.is_alive()
    assert queue.get() == "Corolla"
    second.join(timeout=5)
    assert queue.get() == "Swift"


@pytest.fixture
def clock() -> list[float]:
    return [0.0]


@pytest.fixture
def holds(clock: list[float]) -> Holds:
    return Holds(seconds=300, now=lambda: clock[0])


def test_one_of_many_customers_gets_the_hold(holds: Holds) -> None:
    results: Queue[bool] = Queue()
    threads = [
        threading.Thread(target=lambda n=n: results.put(holds.hold("Defender", f"c{n}")))
        for n in range(20)
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert sum(results.get() for _ in threads) == 1


def test_an_old_hold_does_not_count(holds: Holds, clock: list[float]) -> None:
    assert holds.hold("Defender", "Asha")
    clock[0] = 299.0
    assert not holds.hold("Defender", "Ravi")
    clock[0] = 300.0
    assert not holds.confirm("Defender", "Asha")
    assert holds.hold("Defender", "Ravi")


def test_a_sold_car_stays_sold(holds: Holds, clock: list[float]) -> None:
    holds.hold("Defender", "Asha")
    assert holds.confirm("Defender", "Asha")
    clock[0] = 10_000.0
    assert not holds.hold("Defender", "Ravi")
    assert not holds.confirm("Defender", "Asha")


def test_the_pool_gets_the_item_back_after_an_error() -> None:
    pool = Pool(["scanner 1"])
    with pytest.raises(LookupError):
        with pool.borrow(timeout=1):
            raise LookupError
    with pool.borrow(timeout=0.01) as scanner:
        assert scanner == "scanner 1"


def test_an_empty_pool_times_out() -> None:
    pool = Pool(["scanner 1"])
    with pool.borrow(timeout=1), pytest.raises(TimeoutError):
        with pool.borrow(timeout=0.01):
            pass
