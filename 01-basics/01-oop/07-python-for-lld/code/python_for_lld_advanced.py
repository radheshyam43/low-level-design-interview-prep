"""
PYTHON FOR LLD: GO DEEPER
=========================
dataclass, Enum and Protocol keep a design short and safe.

Read after_python_for_lld.py first. This file answers the questions that come next.

Key concepts:
1. Dataclass options     - frozen, order, slots, __post_init__, replace
2. Value objects         - give domain ideas their own type
3. Enum with behaviour   - allowed status changes in one table
4. Generics              - one repository for many types (repository pattern)
5. Protocol in design    - swap storage without changing the service
6. Context managers      - always clean up, even after an error

How to run:
    python python_for_lld_advanced.py
"""

from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field, replace
from enum import Enum
from typing import Generic, Protocol, TypeVar


# =============================================================================
# 1. DATACLASS OPTIONS
# =============================================================================
"""
    frozen=True      fields cannot be reassigned
    order=True       adds <, >, <=, >= by comparing fields in order
    slots=True       no __dict__: less memory, no new attributes
    __post_init__    runs after the generated __init__, good for checks
    compare=False    leaves a field out of == and ordering
    replace()        makes a changed copy, and runs the checks again
"""


@dataclass(frozen=True, order=True, slots=True)
class PickupRequest:
    """Car pickups from customers, sorted by priority (lower first), then by distance."""

    priority: int
    km: int
    note: str = field(default="", compare=False)

    def __post_init__(self) -> None:
        if self.km <= 0:
            raise ValueError("km must be positive")


def demo_dataclass_options() -> None:
    far, near = PickupRequest(1, 8), PickupRequest(1, 2, note="call on arrival")
    print(sorted([PickupRequest(2, 1), far, near])[0])
    print(near == PickupRequest(1, 2))  # True: note is not compared
    print(replace(far, km=5))
    try:
        replace(far, km=0)
    except ValueError as error:
        print(f"ValueError: {error}")


# =============================================================================
# 2. VALUE OBJECTS INSTEAD OF PRIMITIVES
# =============================================================================
"""
Primitive obsession = using plain strings and numbers for ideas that have rules.

    charge(phone, amount)  and  charge(amount, phone)  look the same to Python
    every function must check the phone number again

A small frozen class checks once. After that, every Phone is known to be valid.
"""


@dataclass(frozen=True)
class Phone:
    number: str

    def __post_init__(self) -> None:
        # isdigit() alone also accepts digits from other scripts
        if not (self.number.isascii() and self.number.isdigit() and len(self.number) == 10):
            raise ValueError("Phone must have 10 digits")

    def masked(self) -> str:
        return "*" * 6 + self.number[-4:]


def demo_value_objects() -> None:
    print(Phone("9000000001").masked())
    try:
        Phone("12345")
    except ValueError as error:
        print(f"ValueError: {error}")


# =============================================================================
# 3. ENUM WITH BEHAVIOUR
# =============================================================================
"""
An Enum can have methods. Keep the allowed status changes in one table, so
the rules are easy to read and no if chain is needed.

If each status also has its own actions, use the State pattern instead.
"""


class BookingStatus(Enum):
    BOOKED = "booked"
    PICKED_UP = "picked up"
    RETURNED = "returned"
    CANCELLED = "cancelled"

    def can_become(self, other: "BookingStatus") -> bool:
        return other in _NEXT[self]


_NEXT: dict[BookingStatus, set[BookingStatus]] = {
    BookingStatus.BOOKED: {BookingStatus.PICKED_UP, BookingStatus.CANCELLED},
    BookingStatus.PICKED_UP: {BookingStatus.RETURNED},
    BookingStatus.RETURNED: set(),  # final
    BookingStatus.CANCELLED: set(),  # final
}


class Booking:
    def __init__(self, booking_id: int) -> None:
        self.id = booking_id
        self._status = BookingStatus.BOOKED

    @property
    def status(self) -> BookingStatus:
        return self._status  # no setter: move_to is the only way to change it

    def move_to(self, status: BookingStatus) -> None:
        if not self._status.can_become(status):
            raise ValueError(f"Cannot go from {self._status.value} to {status.value}")
        self._status = status


def demo_enum() -> None:
    booking = Booking(1)
    booking.move_to(BookingStatus.PICKED_UP)
    print(booking.status)
    print(BookingStatus("booked") is BookingStatus.BOOKED)  # from stored text
    try:
        booking.move_to(BookingStatus.CANCELLED)
    except ValueError as error:
        print(f"ValueError: {error}")


# =============================================================================
# 4 and 5. GENERICS AND PROTOCOL IN A DESIGN
# =============================================================================
"""
Without generics, we would write BookingRepository, CustomerRepository and more,
all with the same code. T stands for "some type that has an id".

    MemoryRepository[Booking]    a type checker now knows get() returns a Booking

BookingService depends on the Repository protocol, not on a real database.
Tests use memory, and the live app can use PostgreSQL. The service is the same.
This is the dependency inversion principle.

REPOSITORY PATTERN: a repository looks like a simple collection (add, get, save) and
hides how data is stored. Business rules stay in Booking and BookingService, and
storage code such as SQL stays in the repository. For a small script with one
table, calling the database directly is simpler.

Python does not check these types when the code runs. Tools such as mypy do.
"""


class HasId(Protocol):
    id: int


T = TypeVar("T", bound=HasId)


class Repository(Protocol[T]):
    def add(self, item: T) -> None: ...
    def get(self, item_id: int) -> T | None: ...
    def save(self, item: T) -> None: ...


class MemoryRepository(Generic[T]):
    def __init__(self) -> None:
        self._items: dict[int, T] = {}

    def add(self, item: T) -> None:
        if item.id in self._items:
            raise ValueError(f"{item.id} already exists")
        self._items[item.id] = item

    def get(self, item_id: int) -> T | None:
        return self._items.get(item_id)

    def save(self, item: T) -> None:
        if item.id not in self._items:
            raise LookupError(f"No item {item.id}")
        self._items[item.id] = item


class BookingService:
    def __init__(self, bookings: Repository[Booking]) -> None:
        self._bookings = bookings

    def book(self, booking_id: int) -> None:
        self._bookings.add(Booking(booking_id))

    def cancel(self, booking_id: int) -> None:
        booking = self._bookings.get(booking_id)
        if booking is None:
            raise LookupError(f"No booking {booking_id}")
        booking.move_to(BookingStatus.CANCELLED)
        self._bookings.save(booking)  # a real database would not notice the change


def demo_generics_and_protocol() -> None:
    bookings: MemoryRepository[Booking] = MemoryRepository()
    service = BookingService(bookings)
    service.book(7)
    service.cancel(7)
    booking = bookings.get(7)
    if booking is not None:  # get() may return None, so check first
        print(booking.status)
    try:
        service.cancel(8)
    except LookupError as error:
        print(f"LookupError: {error}")


# =============================================================================
# 6. CONTEXT MANAGERS
# =============================================================================
"""
"with" guarantees clean-up, even when an error is raised. Two ways to write one:

    a class with __enter__ and __exit__
    a function with @contextmanager and try/finally

Here a car is held for the customer, and released if the payment fails.
"""


class Availability:
    def __init__(self, count: int) -> None:
        self.count = count  # free cars of one model at a branch

    @contextmanager
    def reserve(self) -> Iterator[None]:
        if self.count == 0:
            raise ValueError("No cars available")
        self.count -= 1
        try:
            yield  # the code inside the with block runs here
        except BaseException:
            self.count += 1  # give it back
            raise  # never hide the error


class Timer:
    """The class form. __exit__ runs at the end of the with block."""

    def __init__(self) -> None:
        self.running = False

    def __enter__(self) -> "Timer":
        self.running = True
        return self  # this is what "as timer" receives

    def __exit__(self, *error_details: object) -> None:
        self.running = False  # returning None lets an error continue


def demo_context_managers() -> None:
    cars = Availability(2)
    with cars.reserve():
        pass  # payment worked: the car stays booked
    print(cars.count)
    try:
        with cars.reserve():
            raise ValueError("Payment failed")
    except ValueError as error:
        print(f"ValueError: {error}")
    print(cars.count)  # still 1: the car was given back
    with Timer() as timer:
        print(timer.running)
    print(timer.running)


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Check dataclass fields in __post_init__; copy with replace().
2. Give ideas with rules their own small frozen type.
3. Keep allowed status changes in one table.
4. Use generics when only the type differs.
5. Let services depend on a Protocol, not on a database.
6. Use "with" for anything that must be released.

SYNTAX TO REMEMBER
    @dataclass(frozen=True, order=True, slots=True)
    class MemoryRepository(Generic[T]): ...

    @contextmanager
    def reserve(self): ...
"""


if __name__ == "__main__":
    demos = [
        ("1. Dataclass options", demo_dataclass_options),
        ("2. Value objects", demo_value_objects),
        ("3. Enum with behaviour", demo_enum),
        ("4 and 5. Generics and Protocol", demo_generics_and_protocol),
        ("6. Context managers", demo_context_managers),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
