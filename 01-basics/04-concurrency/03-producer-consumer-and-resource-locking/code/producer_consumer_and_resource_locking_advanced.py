"""
PRODUCER-CONSUMER AND RESOURCE LOCKING: GO DEEPER
=================================================
Limits, errors, time-limited holds, and the ready-made tools.

Read after_producer_consumer_and_resource_locking.py first. This file answers the next questions.

Key concepts:
1. A queue with a limit         - slow down, or say no
2. A worker must survive errors - one bad car must not stop the others
3. Inside a queue               - a condition: wait until something is true
4. Hold a resource for a while  - the idea behind seat booking
5. A pool of resources          - borrow one, and give it back
6. The ready-made version       - ThreadPoolExecutor

How to run:
    python producer_consumer_and_resource_locking_advanced.py
"""

import threading
import time
from collections import deque
from collections.abc import Callable, Iterator
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from queue import Empty, Full, Queue


# =============================================================================
# 1. A QUEUE WITH A LIMIT
# =============================================================================
"""
If cars arrive faster than they are washed, a queue without a limit grows until
the memory is full. With maxsize, the producer feels that the workers are busy.
This is called backpressure. The producer can:

    put(car)               wait until there is space
    put(car, timeout=2)    wait a little, and then raise Full
    put_nowait(car)        raise Full at once

For a website, a quick "please try later" is often better than a long wait.
"""


def accept(yard: Queue[str], car: str) -> str:
    try:
        yard.put_nowait(car)
    except Full:
        return f"{car}: the yard is full, please come back later"
    return f"{car}: accepted"


def demo_limit() -> None:
    yard: Queue[str] = Queue(maxsize=2)
    for car in ["Corolla", "Defender", "Swift"]:
        print(accept(yard, car))


# =============================================================================
# 2. A WORKER MUST SURVIVE ERRORS
# =============================================================================
"""
An error that nobody catches ends the thread. The queue then fills up, and no
one notices.

The worker catches the error for one item, records it, and takes the next one.
task_done() is in "finally", because queue.join() waits until every item has
been marked as done.

close() stops the workers: one None for each of them, as in the lesson. The None
values go to the end of the queue, so cars that are already waiting are washed
first. After close(), add() says no, because nobody would wash the car.

The threads are also daemon threads. If you forget close(), they do not keep the
program open.
"""


class Workshop:
    def __init__(self, work: Callable[[str], None], workers: int) -> None:
        self._work = work
        self._jobs: Queue[str | None] = Queue()
        self._lock = threading.Lock()
        self._errors: list[str] = []
        self._closed = False
        self._threads = [
            threading.Thread(target=self._run, daemon=True)
            for _ in range(workers)
        ]
        for thread in self._threads:
            thread.start()

    def _run(self) -> None:
        while True:
            car = self._jobs.get()
            try:
                if car is None:
                    return  # "finally" still runs
                self._work(car)
            except Exception as error:
                with self._lock:
                    self._errors.append(f"{car}: {error}")
            finally:
                self._jobs.task_done()

    def add(self, car: str) -> None:
        with self._lock:  # no car may slip in behind the None values
            if self._closed:
                raise RuntimeError("the workshop is closed")
            self._jobs.put(car)

    def wait(self) -> list[str]:
        self._jobs.join()
        with self._lock:
            return sorted(self._errors)

    def close(self) -> None:
        with self._lock:
            if not self._closed:
                self._closed = True
                for _ in self._threads:
                    self._jobs.put(None)
        for thread in self._threads:
            thread.join()


def demo_errors() -> None:
    def wash(car: str) -> None:
        if car == "Swift":
            raise ValueError("no key")

    workshop = Workshop(wash, workers=2)
    for car in ["Corolla", "Swift", "Defender"]:
        workshop.add(car)
    print(workshop.wait())
    workshop.close()


# =============================================================================
# 3. INSIDE A QUEUE
# =============================================================================
"""
Interviewers may ask you to write a queue yourself. A Condition is a lock that
threads can wait on. wait() opens the lock, sleeps, and takes the lock again.

wait_for(test) repeats the test after every wake-up. This matters: another
thread may have taken the item first. With a plain wait(), write "while", and
never "if".

Two conditions share one lock, so that a put wakes a reader, and a get wakes a
writer.

To stop the readers, put one None for each of them, as in the lesson.
"""


class SmallQueue:
    def __init__(self, limit: int) -> None:
        if limit < 1:
            raise ValueError("limit must be at least 1")  # put() would wait forever
        self._items: deque[str | None] = deque()
        self._limit = limit
        lock = threading.Lock()
        self._not_empty = threading.Condition(lock)
        self._not_full = threading.Condition(lock)

    def put(self, item: str | None) -> None:
        with self._not_full:
            self._not_full.wait_for(lambda: len(self._items) < self._limit)
            self._items.append(item)
            self._not_empty.notify()

    def get(self) -> str | None:
        with self._not_empty:
            self._not_empty.wait_for(lambda: len(self._items) > 0)
            item = self._items.popleft()
            self._not_full.notify()
            return item


def demo_condition() -> None:
    queue = SmallQueue(limit=1)
    cars = ["Corolla", "Defender", "Swift"]
    producer = threading.Thread(target=lambda: [queue.put(car) for car in cars])
    producer.start()
    print([queue.get() for _ in cars])
    producer.join()


# =============================================================================
# 4. HOLD A RESOURCE FOR A WHILE
# =============================================================================
"""
A customer needs five minutes to pay. Holding a real lock for so long is wrong:
if the customer closes the app, the lock stays closed.

Store the hold as data: who has it, and until when. A short lock protects the
table. A hold that is too old does not count, so nothing has to clean up.

Movie seats, hotel rooms and rental cars all work in this way. With several
servers, the table is in a database, or in Redis with an expiry time.
"""


class Holds:
    def __init__(self, seconds: float, now: Callable[[], float] = time.monotonic) -> None:
        self._seconds = seconds
        self._now = now
        self._lock = threading.Lock()
        self._holds: dict[str, tuple[str, float]] = {}  # car: (customer, until)
        self._sold: dict[str, str] = {}

    def hold(self, car: str, customer: str) -> bool:
        with self._lock:
            owner = self._owner(car)
            if car in self._sold or owner not in (None, customer):
                return False
            # the same customer may call this again to get more time
            self._holds[car] = (customer, self._now() + self._seconds)
            return True

    def confirm(self, car: str, customer: str) -> bool:
        with self._lock:
            if self._owner(car) != customer:
                return False  # too late, or never held
            del self._holds[car]
            self._sold[car] = customer
            return True

    def _owner(self, car: str) -> str | None:
        """Call this only while holding the lock."""
        customer, until = self._holds.get(car, (None, 0.0))
        return customer if self._now() < until else None


def demo_hold() -> None:
    clock = [0.0]
    holds = Holds(seconds=300, now=lambda: clock[0])
    print(holds.hold("Defender", "Asha"), holds.hold("Defender", "Ravi"))
    clock[0] = 300.0  # Asha did not pay in time
    print(holds.hold("Defender", "Ravi"))
    print(holds.confirm("Defender", "Asha"), holds.confirm("Defender", "Ravi"))


# =============================================================================
# 5. A POOL OF RESOURCES
# =============================================================================
"""
Some things are few and slow to create, such as database connections, or the
two scanners at the desk. Put them in a queue. get() borrows one and waits if
none is free. put() gives it back.

The context manager gives it back even after an error. Without that, the pool
would become empty one error at a time.
"""


class Pool:
    def __init__(self, items: list[str]) -> None:
        self._free: Queue[str] = Queue()
        for item in items:
            self._free.put(item)

    @contextmanager
    def borrow(self, timeout: float) -> Iterator[str]:
        try:
            item = self._free.get(timeout=timeout)
        except Empty:
            raise TimeoutError("everything is in use") from None
        try:
            yield item
        finally:
            self._free.put(item)


def demo_pool() -> None:
    pool = Pool(["scanner 1"])
    with pool.borrow(timeout=1) as scanner:
        print("using", scanner)
        try:
            with pool.borrow(timeout=0.01):
                print("never printed")
        except TimeoutError as error:
            print(f"TimeoutError: {error}")
    with pool.borrow(timeout=1) as scanner:
        print("using", scanner, "again")


# =============================================================================
# 6. THE READY-MADE VERSION
# =============================================================================
"""
For "run these jobs with a few threads", Python has the queue, the workers and
the stopping built in. map() keeps the order of the input. An error appears
when you read the result, so it is not lost.

    waiting for network or files      threads, or asyncio
    heavy calculation                 processes: ProcessPoolExecutor
    thousands of open connections     asyncio

In normal Python, the GIL lets one thread at a time run Python code. So threads
do not speed up a calculation, but they do help when the work is waiting.
"""


def check_fuel(car: str) -> str:
    time.sleep(0.05)  # pretend that this asks the car over the network
    return f"{car}: full"


def demo_executor() -> None:
    cars = ["Corolla", "Defender", "Swift", "Nexon EV"]
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as pool:
        print(list(pool.map(check_fuel, cars)))
    # one after the other, this would take at least 0.20 seconds
    print("faster than one by one:", time.perf_counter() - start < 0.2)


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Give every queue a limit, and decide what happens when it is full.
2. Catch errors for each item, so that the worker survives.
3. With a condition, test again after every wake-up.
4. A long hold is data with a time limit, and not a lock.
5. Borrow from a pool with "with".
6. Use ThreadPoolExecutor before you write your own workers.

SYNTAX TO REMEMBER
    Queue(maxsize=100)
    condition.wait_for(lambda: len(self._items) > 0)

    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(check_fuel, cars))
"""


if __name__ == "__main__":
    demos = [
        ("1. A queue with a limit", demo_limit),
        ("2. A worker must survive errors", demo_errors),
        ("3. Inside a queue", demo_condition),
        ("4. Hold a resource for a while", demo_hold),
        ("5. A pool of resources", demo_pool),
        ("6. The ready-made version", demo_executor),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
