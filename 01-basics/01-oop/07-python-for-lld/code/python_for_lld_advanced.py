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
class Delivery:
    """Sorted by priority (lower first), then by distance."""

    priority: int
    km: int
    note: str = field(default="", compare=False)

    def __post_init__(self) -> None:
        if self.km <= 0:
            raise ValueError("km must be positive")


def demo_dataclass_options() -> None:
    far, near = Delivery(1, 8), Delivery(1, 2, note="ring bell")
    print(sorted([Delivery(2, 1), far, near])[0])
    print(near == Delivery(1, 2))  # True: note is not compared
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


class OrderStatus(Enum):
    PLACED = "placed"
    PREPARING = "preparing"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

    def can_become(self, other: "OrderStatus") -> bool:
        return other in _NEXT[self]


_NEXT: dict[OrderStatus, set[OrderStatus]] = {
    OrderStatus.PLACED: {OrderStatus.PREPARING, OrderStatus.CANCELLED},
    OrderStatus.PREPARING: {OrderStatus.DELIVERED},
    OrderStatus.DELIVERED: set(),  # final
    OrderStatus.CANCELLED: set(),  # final
}


class Order:
    def __init__(self, order_id: int) -> None:
        self.id = order_id
        self._status = OrderStatus.PLACED

    @property
    def status(self) -> OrderStatus:
        return self._status  # no setter: move_to is the only way to change it

    def move_to(self, status: OrderStatus) -> None:
        if not self._status.can_become(status):
            raise ValueError(f"Cannot go from {self._status.value} to {status.value}")
        self._status = status


def demo_enum() -> None:
    order = Order(1)
    order.move_to(OrderStatus.PREPARING)
    print(order.status)
    print(OrderStatus("placed") is OrderStatus.PLACED)  # from stored text
    try:
        order.move_to(OrderStatus.CANCELLED)
    except ValueError as error:
        print(f"ValueError: {error}")


# =============================================================================
# 4 and 5. GENERICS AND PROTOCOL IN A DESIGN
# =============================================================================
"""
Without generics, we would write OrderRepository, CustomerRepository and more,
all with the same code. T stands for "some type that has an id".

    MemoryRepository[Order]    a type checker now knows get() returns an Order

OrderService depends on the Repository protocol, not on a real database.
Tests use memory, and the live app can use PostgreSQL. The service is the same.
This is the dependency inversion principle.

REPOSITORY PATTERN: a repository looks like a simple collection (add, get, save) and
hides how data is stored. Business rules stay in Order and OrderService, and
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


class OrderService:
    def __init__(self, orders: Repository[Order]) -> None:
        self._orders = orders

    def place(self, order_id: int) -> None:
        self._orders.add(Order(order_id))

    def cancel(self, order_id: int) -> None:
        order = self._orders.get(order_id)
        if order is None:
            raise LookupError(f"No order {order_id}")
        order.move_to(OrderStatus.CANCELLED)
        self._orders.save(order)  # a real database would not notice the change


def demo_generics_and_protocol() -> None:
    orders: MemoryRepository[Order] = MemoryRepository()
    service = OrderService(orders)
    service.place(7)
    service.cancel(7)
    order = orders.get(7)
    if order is not None:  # get() may return None, so check first
        print(order.status)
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

Here a stock item is held, and released if the payment fails.
"""


class Stock:
    def __init__(self, count: int) -> None:
        self.count = count

    @contextmanager
    def reserve(self) -> Iterator[None]:
        if self.count == 0:
            raise ValueError("Out of stock")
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
    stock = Stock(2)
    with stock.reserve():
        pass  # payment worked: the item stays sold
    print(stock.count)
    try:
        with stock.reserve():
            raise ValueError("Payment failed")
    except ValueError as error:
        print(f"ValueError: {error}")
    print(stock.count)  # still 1: the item was given back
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
