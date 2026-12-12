"""
RACE CONDITIONS AND LOCKS: GO DEEPER
====================================
Protect shared data, hold it for a while, and do the same with many servers.

Read after_race_conditions_and_locks.py first. This file answers the next questions.

Key concepts:
1. Why += is not safe                           - read, add, write are three steps
2. Calling a locked method from a locked method - Lock, RLock, or a private method
3. Hold first, then pay                         - free the car if the payment fails
4. More than one at a time                      - a semaphore counts
5. Two servers                                  - the database must decide

How to run:
    python race_conditions_and_locks_advanced.py
"""

import sqlite3
import threading
from collections.abc import Callable


# =============================================================================
# 1. WHY += IS NOT SAFE
# =============================================================================
"""
total += 1 reads the value, adds one, and writes it back. If two threads read
the same value, one of the two additions is lost.

Python's GIL runs one thread at a time, but it may switch between the steps. So
it does not protect your data. Some newer Python builds have no GIL at all.

One single step on a built-in list or dict, such as results.append(x), is safe.
The demos and tests use that to collect their results.

Such a bug is rare and hard to repeat. Below, a Barrier makes both threads wait
between the read and the write, so it happens every time.
"""


class KmCounter:
    def __init__(self) -> None:
        self.total = 0
        self._lock = threading.Lock()

    def add_unsafe(self, km: int, pause: Callable[[], object]) -> None:
        seen = self.total
        pause()  # the other thread reads the same value now
        self.total = seen + km

    def add(self, km: int) -> None:
        with self._lock:
            self.total += km


def run_together(*jobs: Callable[[], object]) -> None:
    threads = [threading.Thread(target=job) for job in jobs]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()


def demo_lost_update() -> None:
    counter, meet = KmCounter(), threading.Barrier(2)
    run_together(*[lambda: counter.add_unsafe(100, meet.wait)] * 2)
    print("unsafe:", counter.total)

    counter = KmCounter()
    run_together(*[lambda: counter.add(100)] * 2)
    print("safe:", counter.total)


# =============================================================================
# 2. CALLING A LOCKED METHOD FROM A LOCKED METHOD
# =============================================================================
"""
A normal Lock does not know who holds it. If a thread asks for a lock that it
already holds, it waits for itself, forever.

    RLock             the same thread may take it again
    private method    does the work without locking, and expects the lock

The second way is often clearer: public methods lock, and private methods do
the work.
"""


class Wallet:
    def __init__(self, balance: int) -> None:
        self._balance = balance
        self._lock = threading.Lock()

    def pay(self, amount: int) -> bool:
        with self._lock:
            return self._take(amount)

    def pay_with_fee(self, amount: int, fee: int) -> bool:
        with self._lock:
            return self._take(amount + fee)  # calling pay() here would hang

    def _take(self, amount: int) -> bool:
        """Call this only while holding the lock."""
        if amount > self._balance:
            return False
        self._balance -= amount
        return True


def demo_lock_twice() -> None:
    plain, reentrant = threading.Lock(), threading.RLock()
    with plain, reentrant:
        # blocking=False: answer at once instead of waiting
        print("Lock again:", plain.acquire(blocking=False))
        print("RLock again:", reentrant.acquire(blocking=False))
        reentrant.release()
    print(Wallet(1000).pay_with_fee(900, fee=50))


# =============================================================================
# 3. HOLD FIRST, THEN PAY
# =============================================================================
"""
The lesson marks the car before the payment, so that nobody waits. If the
payment fails, the mark must go away.

There are two short locked parts, and the slow work is between them. The car
has three states: free, held and booked.

If the whole program stops during the payment, the car stays held. Topic 3
solves this with a time limit.
"""


class HoldableCar:
    def __init__(self) -> None:
        self._status = "free"
        self._lock = threading.Lock()

    @property
    def status(self) -> str:
        with self._lock:
            return self._status

    def book(self, pay: Callable[[], None]) -> bool:
        with self._lock:
            if self._status != "free":
                return False
            self._status = "held"
        try:
            pay()
        except Exception:
            with self._lock:
                self._status = "free"
            raise
        with self._lock:
            self._status = "booked"
        return True


def demo_hold_then_pay() -> None:
    car = HoldableCar()

    def refused() -> None:
        raise ConnectionError("the bank did not answer")

    try:
        car.book(refused)
    except ConnectionError as error:
        print(f"ConnectionError: {error}, car is {car.status}")
    print(car.book(lambda: None), car.status)


# =============================================================================
# 4. MORE THAN ONE AT A TIME
# =============================================================================
"""
A lock lets one thread in. A semaphore lets in a fixed number. The workshop has
two washing bays, so two cars can be washed at once, and the third waits.

A semaphore limits how many work. It does not protect shared data, so the
counters below still need a lock.
"""


class CarWash:
    def __init__(self, bays: int) -> None:
        self._bays = threading.BoundedSemaphore(bays)
        self._lock = threading.Lock()
        self._inside = 0
        self.most_inside = 0

    def wash(self, work: Callable[[], object]) -> None:
        with self._bays:
            with self._lock:
                self._inside += 1
                self.most_inside = max(self.most_inside, self._inside)
            try:
                work()
            finally:  # count down even if the work fails
                with self._lock:
                    self._inside -= 1


def demo_semaphore() -> None:
    wash, meet = CarWash(bays=2), threading.Barrier(2)
    # the barrier proves that two cars are really inside together
    run_together(*[lambda: wash.wash(meet.wait)] * 6)
    print("most cars inside at once:", wash.most_inside)


# =============================================================================
# 5. TWO SERVERS
# =============================================================================
"""
A threading.Lock works inside one process. A second server has its own lock, so
both can say yes. The check and the change must happen in the place that both
share: the database.

Put the check into the UPDATE. The database runs it as one step, and tells you
how many rows changed. If the answer is 0, someone else was first.

A version number does the same for larger edits. You update only if the version
is still the one you read. This is called optimistic locking: nobody waits, and
the loser tries again.
"""


def new_database() -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE car (model TEXT, booked_by TEXT, price INT, version INT)")
    db.execute("INSERT INTO car VALUES ('Defender', NULL, 900, 1)")
    return db


def book(db: sqlite3.Connection, model: str, customer: str) -> bool:
    cursor = db.execute(
        "UPDATE car SET booked_by = ? WHERE model = ? AND booked_by IS NULL",
        (customer, model),
    )
    db.commit()
    return cursor.rowcount == 1


def change_price(db: sqlite3.Connection, model: str, price: int, version_read: int) -> bool:
    cursor = db.execute(
        "UPDATE car SET price = ?, version = version + 1 WHERE model = ? AND version = ?",
        (price, model, version_read),
    )
    db.commit()
    return cursor.rowcount == 1


def demo_database() -> None:
    db = new_database()
    print(book(db, "Defender", "Asha"), book(db, "Defender", "Ravi"))
    # both read version 1, and then both try to save
    print(change_price(db, "Defender", 950, version_read=1))
    print(change_price(db, "Defender", 800, version_read=1))


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Reading, changing and writing are separate steps, with or without a GIL.
2. Public methods lock. Private methods do the work.
3. Hold, do the slow work without the lock, then confirm or free.
4. A semaphore limits how many. A lock protects data.
5. With several servers, the database must do the check and the change.

SYNTAX TO REMEMBER
    with self._lock: ...
    with threading.BoundedSemaphore(2): ...

    UPDATE car SET booked_by = ? WHERE model = ? AND booked_by IS NULL
"""


if __name__ == "__main__":
    demos = [
        ("1. Why += is not safe", demo_lost_update),
        ("2. Calling a locked method from a locked method", demo_lock_twice),
        ("3. Hold first, then pay", demo_hold_then_pay),
        ("4. More than one at a time", demo_semaphore),
        ("5. Two servers", demo_database),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
