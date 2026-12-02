"""
ENCAPSULATION: GO DEEPER
========================
Encapsulation = keep data and its rules together, and let the data change
only through methods that check those rules.

Read after_encapsulation.py first. This file answers the questions that come next.

Key concepts:
1. Access levels    - public, _internal, and __mangled names
2. Properties       - rules and calculated values behind a simple attribute
3. Descriptors      - write a rule once, reuse it on many fields
4. Read-only views  - show data without giving it away
5. Thread safety    - keep the rules true when many threads run
6. Two objects      - move money between fuel cards without a deadlock

How to run:
    python encapsulation_advanced.py
"""

import threading
from collections.abc import Callable
from itertools import count
from typing import Any


# =============================================================================
# 1. ACCESS LEVELS
# =============================================================================
"""
Python has no truly private attributes. It has three naming styles:

    code      public      anyone may use it
    _code     internal    "please do not touch" (a convention only)
    __code    mangled     Python renames it to _ClassName__code

Mangling is not for security. It stops a child class from overwriting
its parent's attribute by accident.
"""


class KeyFob:
    """Parent class with a mangled attribute."""

    def __init__(self) -> None:
        self.__code = "KEY-1234"  # stored as _KeyFob__code

    def parent_code(self) -> str:
        return self.__code  # always reads _KeyFob__code


class SmartKeyFob(KeyFob):
    """The child uses the same name, but the two do not clash."""

    def __init__(self) -> None:
        super().__init__()
        self.__code = "SMART-99"  # stored as _SmartKeyFob__code


def demo_access_levels() -> None:
    fob = SmartKeyFob()
    print(vars(fob))  # both values exist, under different names
    print(fob.parent_code())  # KEY-1234: the parent's value is safe
    try:
        fob.__code  # no attribute has this exact name
    except AttributeError as error:
        print(f"AttributeError: {error}")
    print(fob._KeyFob__code)  # it can still be reached, so it is not private


# =============================================================================
# 2. PROPERTIES: RULES AND CALCULATED VALUES
# =============================================================================
"""
A property looks like an attribute but runs a method. It is useful for:

- checking a value before storing it     (setter)
- calculating a value when it is read    (getter only, so read-only)

Storing a value that can be calculated is risky, because the two can
stop matching. Calculate it instead.
"""


class RentalBill:
    """rent is checked. tax and total are calculated, never stored."""

    TAX_PERCENT = 5

    def __init__(self, rent: int) -> None:
        self.rent = rent  # goes through the setter, so it is checked too

    @property
    def rent(self) -> int:
        return self._rent

    @rent.setter
    def rent(self, value: int) -> None:
        if value < 0:
            raise ValueError("rent cannot be negative")
        self._rent = value

    @property
    def tax(self) -> int:
        return self._rent * self.TAX_PERCENT // 100

    @property
    def total(self) -> int:
        return self._rent + self.tax


def demo_properties() -> None:
    bill = RentalBill(200)
    print(bill.total)  # 210
    bill.rent = 400
    print(bill.total)  # 420: it can never be out of date
    try:
        bill.total = 1  # no setter, so this fails
    except AttributeError:
        print("AttributeError: total is read-only")


# =============================================================================
# 3. DESCRIPTORS: ONE RULE, MANY FIELDS
# =============================================================================
"""
If five fields must be positive, five properties would repeat the same rule.
A descriptor is a class that holds the rule. Python calls:

    __set_name__   when the class is created, to tell it the field's name
    __get__        when the field is read
    __set__        when the field is assigned

property itself is a built-in descriptor. SimpleProperty below is a small
copy that shows how it works:

    @SimpleProperty        passes the method to __init__
    bill.total             calls __get__, which calls that method
    bill.total = 1         calls __set__, which refuses
"""


class Positive:
    """A field that accepts only values above zero."""

    def __set_name__(self, owner: type, name: str) -> None:
        self._name = "_" + name  # seats is stored in obj._seats

    def __get__(self, obj: object, owner: type | None = None):
        if obj is None:
            return self  # read from the class (CarSpec.seats), not from an object
        return getattr(obj, self._name)

    def __set__(self, obj: object, value: int) -> None:
        if value <= 0:
            raise ValueError(f"{self._name[1:]} must be positive")
        setattr(obj, self._name, value)


class CarSpec:
    """Two fields, one shared rule."""

    seats = Positive()
    tank_litres = Positive()

    def __init__(self, seats: int, tank_litres: int) -> None:
        self.seats = seats
        self.tank_litres = tank_litres


class SimpleProperty:
    """A read-only property, written by hand."""

    def __init__(self, getter: Callable[[Any], Any]) -> None:
        self._getter = getter

    def __get__(self, obj: object, owner: type | None = None) -> Any:
        if obj is None:
            return self
        return self._getter(obj)

    def __set__(self, obj: object, value: object) -> None:
        raise AttributeError("read-only")


class SimpleRentalBill:
    def __init__(self, rent: int) -> None:
        self._rent = rent

    @SimpleProperty
    def total(self) -> int:
        return self._rent + 5


def demo_descriptors() -> None:
    bill = SimpleRentalBill(200)
    print(bill.total)  # 205: our __get__ called the method
    try:
        bill.total = 1
    except AttributeError as error:
        print(f"AttributeError: {error}")
    spec = CarSpec(seats=5, tank_litres=40)
    print(spec.seats, spec.tank_litres)
    try:
        spec.tank_litres = 0
    except ValueError as error:
        print(f"ValueError: {error}")


# =============================================================================
# 4, 5 and 6. A COMPLETE FUEL CARD
# =============================================================================
"""
The rental company gives each driver a prepaid fuel card, paid at the pump.

4. READ-ONLY VIEW
   Returning self._history would give callers our real list, and they could
   clear it. We return a copy as a tuple.

5. THREAD SAFETY
   pay() checks the balance, then changes it. Between those two steps another
   thread could spend the same money. One lock must cover both steps.
   The GIL does not help: a thread can be paused between them.

6. TWO OBJECTS
   A transfer needs both locks. If one thread locks A then B, and another
   locks B then A, each can wait for the other forever: a deadlock.
   Locking in a fixed order (smaller id first) prevents it.
"""


class FuelCard:
    """A thread-safe prepaid fuel card with a daily spending limit."""

    daily_limit = Positive()  # reuses the descriptor from section 3
    _ids = count(1)  # shared by all cards: 1, 2, 3, ...

    def __init__(self, daily_limit: int = 1000) -> None:
        self._id = next(FuelCard._ids)
        self.daily_limit = daily_limit
        self._balance = 0
        self._spent_today = 0  # resetting it each day is left as an exercise
        self._history: list[int] = []
        self._lock = threading.Lock()  # one lock per card

    @property
    def id(self) -> int:
        """Read-only: the lock order in transfer_to depends on it."""
        return self._id

    @property
    def balance(self) -> int:
        with self._lock:
            return self._balance

    @property
    def history(self) -> tuple[int, ...]:
        """A copy, so callers cannot change our list."""
        with self._lock:
            return tuple(self._history)

    def top_up(self, amount: int) -> None:
        with self._lock:
            self._deposit(amount)

    def pay(self, amount: int) -> None:
        """Check and update under one lock."""
        with self._lock:
            self._withdraw(amount)

    def transfer_to(self, other: "FuelCard", amount: int) -> None:
        """Move money to another card, or change nothing at all."""
        if other is self:
            raise ValueError("Cannot transfer to the same card")  # would lock twice

        first, second = sorted((self, other), key=lambda card: card.id)
        with first._lock, second._lock:  # same order, whichever way money moves
            self._withdraw(amount)  # every check happens here, before any change
            other._deposit(amount)

    # The two helpers below take no lock. The caller must already hold it.
    # Taking it again would block forever, because Lock cannot be re-entered.

    def _deposit(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self._balance += amount
        self._history.append(amount)

    def _withdraw(self, amount: int) -> None:
        # Check every rule first...
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self._balance:
            raise ValueError("Not enough balance")
        if self._spent_today + amount > self.daily_limit:
            raise ValueError("Daily limit reached")
        # ...then change the data, so a failed payment changes nothing.
        self._balance -= amount
        self._spent_today += amount
        self._history.append(-amount)


def demo_read_only_view() -> None:
    card = FuelCard()
    card.top_up(500)
    print(card.history)
    try:
        card.history.append(999)  # a tuple has no append
    except AttributeError as error:
        print(f"AttributeError: {error}")


def demo_thread_safety() -> None:
    card = FuelCard(daily_limit=5000)
    card.top_up(1000)

    def spend() -> None:
        try:
            card.pay(100)
        except ValueError:
            pass  # not enough balance: expected for most threads

    threads = [threading.Thread(target=spend) for _ in range(30)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print(card.balance)  # 0: exactly 10 payments passed, never a negative balance


def demo_transfer() -> None:
    asha, ravi = FuelCard(daily_limit=300), FuelCard()
    asha.top_up(500)
    asha.transfer_to(ravi, 200)
    print(asha.balance, ravi.balance)
    try:
        asha.transfer_to(ravi, 200)  # 200 + 200 is above the limit of 300
    except ValueError as error:
        print(f"ValueError: {error}")
    print(asha.balance, ravi.balance)  # unchanged


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. _name is a convention. __name avoids clashes with child classes.
2. Use a property to check a value, or to calculate one.
3. Use a descriptor when many fields share a rule.
4. Never return your internal list. Return a copy.
5. The check and the update belong under the same lock.
6. With two locks, always take them in the same order.

SYNTAX TO REMEMBER
    @property                      # read
    def total(self): ...

    @total.setter                  # write
    def total(self, value): ...

    with self._lock:               # released even if an error is raised
        ...
"""


if __name__ == "__main__":
    demos = [
        ("1. Access levels", demo_access_levels),
        ("2. Properties", demo_properties),
        ("3. Descriptors", demo_descriptors),
        ("4. Read-only view", demo_read_only_view),
        ("5. Thread safety", demo_thread_safety),
        ("6. Transfer", demo_transfer),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
