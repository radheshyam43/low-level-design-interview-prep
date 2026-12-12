"""
DEADLOCKS AND LOCK ORDERING: GO DEEPER
======================================
Why threads get stuck, other ways out, and how to find the problem.

Read after_deadlocks_and_lock_ordering.py first. This file answers the next questions.

Key concepts:
1. Four conditions       - a deadlock needs all of them
2. Give up and try again - with a random pause
3. Calls to other code   - never while holding a lock
4. Check the order       - an error today is better than a hang next month
5. Find a stuck thread   - ask Python what each thread is doing

How to run:
    python deadlocks_and_lock_ordering_advanced.py
"""

import random
import sys
import threading
import time
from collections.abc import Callable, Iterator
from contextlib import contextmanager


# =============================================================================
# 1. FOUR CONDITIONS
# =============================================================================
"""
    1. only one thread can hold a lock          share read-only data instead
    2. a thread holds one, and waits for more   take all of them, or none
    3. nobody can take a lock away              give up after some time
    4. the waiting makes a circle               use a fixed order

Remove one, and a deadlock is not possible. The lesson removes number 4. The
function below removes number 2: it never waits while it holds a lock.
"""


def take_both(first: threading.Lock, second: threading.Lock) -> bool:
    """Take both locks, or none. The caller must release them."""
    if not first.acquire(blocking=False):
        return False
    if not second.acquire(blocking=False):
        first.release()
        return False
    return True


def demo_four_conditions() -> None:
    pune, mumbai = threading.Lock(), threading.Lock()
    mumbai.acquire()  # someone else is using Mumbai
    print(take_both(pune, mumbai), "pune is locked:", pune.locked())
    mumbai.release()
    print(take_both(pune, mumbai), "pune is locked:", pune.locked())


# =============================================================================
# 2. GIVE UP AND TRY AGAIN
# =============================================================================
"""
Use this when you cannot choose an order. A thread that gives up must open the
locks that it holds, wait a little, and then start again.

The pause must be random. If two threads always wait for the same time, they
can meet again and again. They are busy, but nothing gets done. This is called
a livelock.

The number of tries has a limit, so the caller gets an answer in the end.
"""


def with_retry(
    first: threading.Lock,
    second: threading.Lock,
    work: Callable[[], None],
    tries: int = 50,
) -> bool:
    for _ in range(tries):
        if take_both(first, second):
            try:
                work()
            finally:
                second.release()
                first.release()
            return True
        time.sleep(random.uniform(0.001, 0.005))
    return False


def demo_retry() -> None:
    pune, mumbai, moved = threading.Lock(), threading.Lock(), []
    threads = [
        threading.Thread(target=with_retry, args=(pune, mumbai, lambda: moved.append("a"))),
        threading.Thread(target=with_retry, args=(mumbai, pune, lambda: moved.append("b"))),
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print("moves done:", len(moved))


# =============================================================================
# 3. CALLS TO OTHER CODE
# =============================================================================
"""
UnsafeCar tells its listener while the lock is held. The listener asks the car
for its status, and that needs the same lock. The thread waits for itself.

SafeCar changes the data inside the lock, and calls the listener after it.

In UnsafeCar, status() gives up after a short time, so that the demo can end.
"""


class UnsafeCar:
    def __init__(self, listener: Callable[[], None]) -> None:
        self._listener = listener
        self._status = "rented"
        self._lock = threading.Lock()

    def status(self) -> str:
        if not self._lock.acquire(timeout=0.05):
            return "stuck"
        try:
            return self._status
        finally:
            self._lock.release()

    def give_back(self) -> None:
        with self._lock:
            self._status = "free"
            self._listener()


class SafeCar(UnsafeCar):
    def give_back(self) -> None:
        with self._lock:
            self._status = "free"
        self._listener()  # the lock is open again


def demo_other_code() -> None:
    for kind in (UnsafeCar, SafeCar):
        seen: list[str] = []
        car = kind(listener=lambda: seen.append(car.status()))
        car.give_back()
        print(kind.__name__, seen)


# =============================================================================
# 4. CHECK THE ORDER
# =============================================================================
"""
A wrong order may work for months, until two threads meet at the wrong moment.
RankedLock finds it on the first run, even with one thread.

Each lock has a number, and a thread may only take a higher number than the one
it holds. threading.local() gives every thread its own list.
"""


_held = threading.local()


class RankedLock:
    def __init__(self, name: str, rank: int) -> None:
        self.name = name
        self.rank = rank
        self._lock = threading.Lock()

    @contextmanager
    def hold(self) -> Iterator[None]:
        mine: list[RankedLock] = _held.__dict__.setdefault("locks", [])
        if mine and mine[-1].rank >= self.rank:
            raise RuntimeError(f"Take {self.name} before {mine[-1].name}")
        with self._lock:
            mine.append(self)
            try:
                yield
            finally:
                mine.pop()


def demo_check_the_order() -> None:
    pune, mumbai = RankedLock("pune", 1), RankedLock("mumbai", 2)
    with pune.hold(), mumbai.hold():
        print("right order")
    try:
        with mumbai.hold(), pune.hold():
            print("never printed")
    except RuntimeError as error:
        print(f"RuntimeError: {error}")


# =============================================================================
# 5. FIND A STUCK THREAD
# =============================================================================
"""
A deadlock gives no error. The program does nothing, and the processor is idle.
Look at the line where each thread is waiting.

    python -X faulthandler app.py     then send the signal SIGABRT
    py-spy dump --pid 1234            a separate tool, for a running program

The first one stops the program. Inside the program, sys._current_frames() has
the same facts. Give your threads names, so that you can tell them apart.

Databases look for circles themselves. They stop one of the transactions with an
error, and your code should then run that transaction again.
"""


def waiting_in(thread: threading.Thread) -> str:
    frame = sys._current_frames().get(thread.ident or 0)
    return frame.f_code.co_name if frame else "finished"


def demo_find() -> None:
    lock = threading.Lock()

    def wait_for_pune() -> None:
        with lock:
            pass

    with lock:
        thread = threading.Thread(target=wait_for_pune, name="Ravi's move")
        thread.start()
        time.sleep(0.05)
        print(f"{thread.name} is waiting in {waiting_in(thread)}()")
    thread.join()
    print(f"{thread.name}: {waiting_in(thread)}")


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. A deadlock needs four conditions. Remove one.
2. If you cannot order the locks, take all or none, and wait a random time.
3. Never call other code while holding a lock.
4. A ranked lock finds a wrong order on the first run.
5. Look at where each thread waits. Databases stop one transaction for you.

SYNTAX TO REMEMBER
    lock.acquire(blocking=False)
    lock.acquire(timeout=1)

    first, second = sorted([a, b], key=lambda branch: branch.id)
"""


if __name__ == "__main__":
    demos = [
        ("1. Four conditions", demo_four_conditions),
        ("2. Give up and try again", demo_retry),
        ("3. Calls to other code", demo_other_code),
        ("4. Check the order", demo_check_the_order),
        ("5. Find a stuck thread", demo_find),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
