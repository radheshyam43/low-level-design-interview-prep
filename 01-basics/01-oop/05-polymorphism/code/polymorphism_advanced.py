"""
POLYMORPHISM: GO DEEPER
=======================
Polymorphism = one call, many behaviours.

Read after_polymorphism.py first. This file answers the questions that come next.

Key concepts:
1. Duck typing           - no common parent needed
2. Operator overloading  - +, ==, < and sum() on your own class
3. Container methods     - make len(), in and for work on your object
4. Callable objects      - an object you can call like a function
5. singledispatch        - choose a function by the type of its argument
6. Null object           - a "do nothing" object instead of None checks

How to run:
    python polymorphism_advanced.py
"""

from collections.abc import Callable, Iterator
from dataclasses import dataclass
from functools import singledispatch, total_ordering


# =============================================================================
# 1. DUCK TYPING
# =============================================================================
"""
"If it quacks like a duck, treat it as a duck."

Python does not ask for a common parent. It only needs the method to exist
when it is called. If it does not exist, you get an AttributeError.
"""


class SmsChannel:
    def send(self, text: str) -> str:
        return f"SMS: {text}"


class AppChannel:  # no relation to SmsChannel
    def send(self, text: str) -> str:
        return f"App: {text}"


def notify(channels: list, text: str) -> list[str]:
    return [channel.send(text) for channel in channels]


def demo_duck_typing() -> None:
    print(notify([SmsChannel(), AppChannel()], "Booking confirmed"))
    try:
        notify(["email"], "Booking confirmed")  # a string has no send()
    except AttributeError as error:
        print(f"AttributeError: {error}")


# =============================================================================
# 2. OPERATOR OVERLOADING
# =============================================================================
"""
a + b calls a.__add__(b). Your class decides what it means.

    Return NotImplemented for types you do not support. Python then tries the
    other object, and raises TypeError if that fails too. Do not raise it yourself.

    sum() starts with 0, so it calls 0 + money. That needs __radd__.

    The right type can still be a wrong value. Adding rupees to dollars is a
    ValueError, because both sides are Money but the request makes no sense.

    @total_ordering writes >, >= and <= from __eq__ and __lt__.

Overload only when the meaning is obvious. Nobody can guess car + customer.
"""


@total_ordering
@dataclass(frozen=True, eq=False)  # frozen: the hash must not change. eq=False: we write __eq__
class Money:
    """Whole paise or cents, to avoid floating-point errors."""

    units: int
    currency: str = "INR"

    def _check_currency(self, other: "Money") -> None:
        if self.currency != other.currency:
            raise ValueError(f"Cannot mix {self.currency} and {other.currency}")

    def __add__(self, other: object) -> "Money":
        if not isinstance(other, Money):
            return NotImplemented
        self._check_currency(other)
        return Money(self.units + other.units, self.currency)

    def __radd__(self, other: object) -> "Money":
        if other == 0:  # the starting value used by sum()
            return self
        return NotImplemented

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        return (self.units, self.currency) == (other.units, other.currency)

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        self._check_currency(other)
        return self.units < other.units

    def __hash__(self) -> int:
        return hash((self.units, self.currency))

    def __repr__(self) -> str:
        return f"Money({self.units}, {self.currency!r})"


def demo_operators() -> None:
    print(Money(8000) + Money(3000))
    print(sum([Money(8000), Money(3000)]))
    print(max(Money(8000), Money(3000)), Money(1) >= Money(2))
    try:
        Money(8000) + 5  # 5 what? rupees or paise?
    except TypeError:
        print("TypeError: cannot add Money and int")
    try:
        Money(8000) + Money(100, "USD")
    except ValueError as error:
        print(f"ValueError: {error}")
    print(Money(100) == Money(100, "USD"))  # False: == should not raise an error


# =============================================================================
# 3. CONTAINER METHODS
# =============================================================================
"""
Built-in functions are polymorphic too. They call special methods:

    len(fleet)          __len__
    "Swift" in fleet    __contains__
    for model in fleet  __iter__
    fleet["Swift"]      __getitem__
"""


class Fleet:
    """Car models and their daily rates."""

    def __init__(self, rates: dict[str, int]) -> None:
        self._rates = dict(rates)  # a copy, so the caller cannot change ours

    def __len__(self) -> int:
        return len(self._rates)

    def __contains__(self, model: object) -> bool:
        return model in self._rates

    def __iter__(self) -> Iterator[str]:
        return iter(self._rates)

    def __getitem__(self, model: str) -> int:
        return self._rates[model]


def demo_containers() -> None:
    fleet = Fleet({"Swift": 1000, "Defender": 1800})
    print(len(fleet), "Swift" in fleet, fleet["Defender"], list(fleet))


# =============================================================================
# 4. CALLABLE OBJECTS
# =============================================================================
"""
An object with __call__ can be called like a function. Use it when the
"function" needs to keep settings or state. Here: the charge for each trip,
by distance, with a minimum.

total_fee accepts any callable: an object, a function or a lambda.
"""


class DistanceFee:
    def __init__(self, per_km: int, minimum: int) -> None:
        self.per_km = per_km
        self.minimum = minimum

    def __call__(self, km: int) -> int:
        return max(km * self.per_km, self.minimum)


def total_fee(trips: list[int], fee: Callable[[int], int]) -> int:
    return sum(fee(km) for km in trips)


def demo_callables() -> None:
    print(total_fee([1, 5], DistanceFee(per_km=10, minimum=20)))  # 20 + 50
    print(total_fee([1, 5], lambda km: 15))  # 15 + 15


# =============================================================================
# 5. singledispatch
# =============================================================================
"""
Sometimes you cannot add a method to a class, because it is built in or comes
from a library. singledispatch picks a function by the type of the first
argument, without a chain of isinstance checks.

For your own classes, a normal method is usually simpler.
"""


@singledispatch
def to_json(value: object) -> str:
    raise TypeError(f"Cannot convert {type(value).__name__}")  # any other type


@to_json.register
def _(value: int) -> str:
    return str(value)


@to_json.register
def _(value: bool) -> str:  # bool is a child of int; the closest type wins
    return "true" if value else "false"


@to_json.register
def _(value: list) -> str:
    return "[" + ", ".join(to_json(item) for item in value) + "]"


def demo_singledispatch() -> None:
    print(to_json([1, True, [2]]))
    try:
        to_json(3.5)
    except TypeError as error:
        print(f"TypeError: {error}")


# =============================================================================
# 6. NULL OBJECT
# =============================================================================
"""
Checking "if coupon is not None" everywhere is easy to forget. A null object
has the same methods and does nothing, so callers need no check.

Do not use it to hide a real error. A missing payment is not "nothing".
"""


class FlatCoupon:
    def __init__(self, amount: int) -> None:
        self.amount = amount

    def apply(self, total: int) -> int:
        return max(total - self.amount, 0)


class NoCoupon:
    def apply(self, total: int) -> int:
        return total


def final_price(total: int, coupon: FlatCoupon | NoCoupon | None = None) -> int:
    coupon = coupon or NoCoupon()  # one check, at the edge
    return coupon.apply(total)


def demo_null_object() -> None:
    print(final_price(4000, FlatCoupon(500)), final_price(4000))


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Duck typing needs the right method, not the right parent.
2. Return NotImplemented from operators for types you do not support.
3. Special methods make your object work with len, in and for.
4. __call__ gives a function that remembers its settings.
5. singledispatch suits types you cannot change.
6. A null object replaces repeated None checks.

SYNTAX TO REMEMBER
    def __add__(self, other): ...
    def __call__(self, km): ...

    @singledispatch
    def to_json(value): ...
"""


if __name__ == "__main__":
    demos = [
        ("1. Duck typing", demo_duck_typing),
        ("2. Operator overloading", demo_operators),
        ("3. Container methods", demo_containers),
        ("4. Callable objects", demo_callables),
        ("5. singledispatch", demo_singledispatch),
        ("6. Null object", demo_null_object),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
