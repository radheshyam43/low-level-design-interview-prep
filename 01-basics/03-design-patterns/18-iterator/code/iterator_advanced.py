"""
ITERATOR: GO DEEPER
===================
Give items one by one, and hide how they are stored.

Read after_iterator.py first. This file answers the next questions.

Key concepts:
1. Iterable and iterator - a book, and a bookmark
2. Work only when asked  - generators are lazy
3. More than one order   - a method for each way to walk
4. Changes during a loop - loop over a copy

How to run:
    python iterator_advanced.py
"""

from collections.abc import Iterable, Iterator
from itertools import islice


# =============================================================================
# 1. ITERABLE AND ITERATOR
# =============================================================================
"""
    iterable    has __iter__, and can be looped over many times (a book)
    iterator    has __next__, and remembers its position (a bookmark)

A for loop calls iter() once, and then next() until StopIteration. The class
below does by hand what yield does for you.

An iterator returns itself from __iter__, so it can be used in a for loop. It
is used up after one pass.
"""


class Countdown:
    """Days left until the car must be returned."""

    def __init__(self, days: int) -> None:
        self._days = days

    def __iter__(self) -> "Countdown":
        return self

    def __next__(self) -> int:
        if self._days <= 0:
            raise StopIteration
        self._days -= 1
        return self._days + 1


def demo_iterator() -> None:
    days = Countdown(3)
    print(next(days))
    print(list(days))
    print(list(days))  # used up


# =============================================================================
# 2. WORK ONLY WHEN ASKED
# =============================================================================
"""
A generator does nothing until someone asks for an item. all_bookings() reads
page after page, but only as far as the caller needs.

This also works for data that is too large for memory, or that never ends.
"""


class BookingApi:
    """Pretend this is a slow website that gives 2 bookings per page."""

    def __init__(self, total: int) -> None:
        self._ids = list(range(1, total + 1))
        self.pages_read = 0

    def page(self, number: int) -> list[int]:
        self.pages_read += 1
        return self._ids[number * 2 : number * 2 + 2]


def all_bookings(api: BookingApi) -> Iterator[int]:
    number = 0
    while page := api.page(number):  # an empty page is the end
        yield from page
        number += 1


def demo_lazy() -> None:
    api = BookingApi(total=1000)
    print(list(islice(all_bookings(api), 3)))
    print(api.pages_read, "pages read")


# =============================================================================
# 3. MORE THAN ONE ORDER
# =============================================================================
"""
__iter__ is the usual order. For other orders, add methods that also give
items one by one. Each method's name says what the order is.
"""


class Garage:
    def __init__(self, cars: Iterable[tuple[str, int]]) -> None:
        self._cars = list(cars)  # (model, price)

    def __iter__(self) -> Iterator[str]:
        return (model for model, _ in self._cars)

    def __len__(self) -> int:
        return len(self._cars)

    def by_price(self) -> Iterator[str]:
        for model, _ in sorted(self._cars, key=lambda car: car[1]):
            yield model

    def cheaper_than(self, limit: int) -> Iterator[str]:
        return (model for model, price in self._cars if price < limit)


def demo_orders() -> None:
    garage = Garage([("Corolla", 500), ("Defender", 900), ("Swift", 400)])
    print(list(garage), len(garage))
    print(list(garage.by_price()))
    print(list(garage.cheaper_than(600)))


# =============================================================================
# 4. CHANGES DURING A LOOP
# =============================================================================
"""
Removing from a list while looping over it skips items, with no error. A dict
raises RuntimeError.

Loop over a copy, or build a new list. With threads, make the copy while
holding the lock, and then loop without it.
"""


def remove_old_wrong(years: list[int]) -> None:
    for year in years:
        if year < 2015:
            years.remove(year)  # the next item moves up and is skipped


def remove_old(years: list[int]) -> None:
    years[:] = [year for year in years if year >= 2015]


def demo_changes() -> None:
    wrong, right = [2010, 2011, 2020], [2010, 2011, 2020]
    remove_old_wrong(wrong)
    remove_old(right)
    print(wrong, right)


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. An iterable can be looped over again. An iterator is used up.
2. Generators work only when asked.
3. Give each extra order its own method.
4. Never change a collection while looping over it.

SYNTAX TO REMEMBER
    def __iter__(self) -> Iterator[str]:
        yield from self._cars.values()

    while page := api.page(number): ...
    islice(items, 3)
"""


if __name__ == "__main__":
    demos = [
        ("1. Iterable and iterator", demo_iterator),
        ("2. Work only when asked", demo_lazy),
        ("3. More than one order", demo_orders),
        ("4. Changes during a loop", demo_changes),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
