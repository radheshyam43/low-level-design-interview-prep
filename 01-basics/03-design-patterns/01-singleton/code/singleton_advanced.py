"""
SINGLETON: GO DEEPER
====================
One object, shared by the whole app.

Read after_singleton.py first. This file answers the next questions.

Key concepts:
1. The __init__ trap      - it runs on every call, and resets the values
2. Simpler ways in Python - a module object, or a cached function
3. Threads                - two threads must not create two objects
4. Pass it in instead     - one object, without hidden shared state

How to run:
    python singleton_advanced.py
"""

import threading
from functools import cache


# =============================================================================
# 1. THE __INIT__ TRAP
# =============================================================================
"""
Python calls __new__ first, and then __init__ on whatever __new__ returned.
So __init__ runs again on every call, even when the object is an old one.
"""


class ResettingSettings:
    _instance: "ResettingSettings | None" = None

    def __new__(cls) -> "ResettingSettings":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self) -> None:
        self.tax_percent = 5  # runs on every ResettingSettings() call


def demo_init_trap() -> None:
    settings = ResettingSettings()
    settings.tax_percent = 12
    ResettingSettings()  # someone only wanted to read the settings
    print(settings.tax_percent)  # 5 again


# =============================================================================
# 2. SIMPLER WAYS IN PYTHON
# =============================================================================
"""
A module is loaded once and then shared, so an object created in a module is
already shared by everyone who imports it.

    # settings.py
    settings = Settings()

If creating the object is slow, use a cached function. It runs on the first
call, and later calls get the same object. The class stays a normal class, so
a test can still create its own.

With threads, @cache may run the function twice if two first calls overlap.
"""


class RentalSettings:
    def __init__(self, tax_percent: int = 5) -> None:
        self.tax_percent = tax_percent


@cache
def get_settings() -> RentalSettings:
    return RentalSettings()


def demo_simpler_ways() -> None:
    print(get_settings() is get_settings())
    print(RentalSettings(18).tax_percent)  # a separate one, for a test


# =============================================================================
# 3. THREADS
# =============================================================================
"""
Two threads can both see "no object yet" and each create one. Put the check
and the creation under one lock.

The first check, outside the lock, only saves time once the object exists.
The second check, inside the lock, is the one that keeps it correct. The
object is fully set up before it is stored, so no thread sees a half-made one.
"""


class BookingNumbers:
    """Gives every booking in this process its own number."""

    _instance: "BookingNumbers | None" = None
    _lock = threading.Lock()
    _last: int

    def __new__(cls) -> "BookingNumbers":
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    made = super().__new__(cls)
                    made._last = 0
                    cls._instance = made
        return cls._instance

    def next(self) -> int:
        with self._lock:  # one object does not make its methods safe
            self._last += 1
            return self._last


def demo_threads() -> None:
    print(BookingNumbers().next(), BookingNumbers().next())


# =============================================================================
# 4. PASS IT IN INSTEAD
# =============================================================================
"""
"There is one" and "everyone can reach it" are two different decisions. You can
have one object and still pass it in. Then each class shows what it needs, and
a test can give it different settings.

This is often the best answer in an interview.
"""


class BillingDesk:
    def __init__(self, settings: RentalSettings) -> None:
        self._settings = settings

    def total(self, rent: int) -> int:
        return rent + rent * self._settings.tax_percent // 100


def demo_pass_it_in() -> None:
    shared = RentalSettings()  # created once, where the app starts
    print(BillingDesk(shared).total(1000))
    print(BillingDesk(RentalSettings(tax_percent=0)).total(1000))  # in a test


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Set the values in __new__, not in __init__.
2. In Python, a module object or a cached function is simpler.
3. With threads, check and create under one lock.
4. One object per process: two servers have two objects.
5. Prefer creating one object and passing it in.

SYNTAX TO REMEMBER
    def __new__(cls): ...

    @cache
    def get_settings() -> RentalSettings: ...
"""


if __name__ == "__main__":
    demos = [
        ("1. The __init__ trap", demo_init_trap),
        ("2. Simpler ways in Python", demo_simpler_ways),
        ("3. Threads", demo_threads),
        ("4. Pass it in instead", demo_pass_it_in),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
