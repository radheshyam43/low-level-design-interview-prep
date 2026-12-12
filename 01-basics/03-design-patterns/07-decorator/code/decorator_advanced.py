"""
DECORATOR: GO DEEPER
====================
Add behaviour by wrapping, without changing the class that is wrapped.

Read after_decorator.py first. This file answers the next questions.

Key concepts:
1. The order matters          - the same layers can give two prices
2. Behaviour, not only prices - count, remember or retry
3. Python's @ syntax          - the same idea for a function
4. A decorator with settings  - one more level of functions

How to run:
    python decorator_advanced.py
"""

from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, Protocol, TypeVar


# =============================================================================
# 1. THE ORDER MATTERS
# =============================================================================
"""
Each layer sees only the result of the layer inside it. A discount on the
outside also covers the extras. A discount on the inside does not.

If the order matters to the business, build the layers in one function, so
that nobody can mix them up.
"""


class Priced(Protocol):
    def cost(self) -> int: ...


class Base:
    def cost(self) -> int:
        return 1000


class Insurance:
    def __init__(self, inner: Priced) -> None:
        self._inner = inner

    def cost(self) -> int:
        return self._inner.cost() + 200


class TenPercentOff:
    def __init__(self, inner: Priced) -> None:
        self._inner = inner

    def cost(self) -> int:
        return self._inner.cost() * 90 // 100


def demo_order() -> None:
    print(TenPercentOff(Insurance(Base())).cost())  # 1080: insurance is discounted
    print(Insurance(TenPercentOff(Base())).cost())  # 1100: insurance at full price


# =============================================================================
# 2. BEHAVIOUR, NOT ONLY PRICES
# =============================================================================
"""
A layer can do work before and after the inner call. Here one layer remembers
answers, and RouteFinder does not know about it.

Each layer has one job, so you can add or remove it where the app starts.
"""


class Routes(Protocol):
    def km(self, start: str, end: str) -> int: ...


class RouteFinder:
    def __init__(self) -> None:
        self.calls = 0

    def km(self, start: str, end: str) -> int:
        self.calls += 1  # pretend that this is slow
        return 150


class RememberedRoutes:
    def __init__(self, inner: Routes) -> None:
        self._inner = inner
        self._known: dict[tuple[str, str], int] = {}

    def km(self, start: str, end: str) -> int:
        if (start, end) not in self._known:
            self._known[start, end] = self._inner.km(start, end)
        return self._known[start, end]


def demo_behaviour() -> None:
    finder = RouteFinder()
    routes = RememberedRoutes(finder)
    routes.km("Pune", "Mumbai")
    routes.km("Pune", "Mumbai")
    print(finder.calls)  # 1: the second answer was remembered


# =============================================================================
# 3. PYTHON'S @ SYNTAX
# =============================================================================
"""
A Python decorator takes a function and returns a new one.

    @announce
    def book(car): ...

means the same as book = announce(book). It runs once, when the function is
defined.

@wraps copies the name and the docstring to the new function. Without it,
book.__name__ would be "wrapper".
"""


P = ParamSpec("P")
R = TypeVar("R")


def announce(function: Callable[P, R]) -> Callable[P, R]:
    @wraps(function)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print(f"start {function.__name__}")
        result = function(*args, **kwargs)
        print(f"end {function.__name__}")
        return result

    return wrapper


@announce
def book(car: str) -> str:
    return f"{car} booked"


def demo_python_syntax() -> None:
    print(book("Corolla"))
    print(book.__name__)


# =============================================================================
# 4. A DECORATOR WITH SETTINGS
# =============================================================================
"""
@retry(times=3) first calls retry(3), which returns the real decorator. So
there are three levels: the settings, the function, and the call.

It retries only ConnectionError. Repeating after any other error would hide a
bug. Retry only work that is safe to do twice: a status check is, a payment
may not be.
"""


def retry(times: int) -> Callable[[Callable[P, R]], Callable[P, R]]:
    if times < 1:
        raise ValueError("times must be at least 1")

    def decorate(function: Callable[P, R]) -> Callable[P, R]:
        @wraps(function)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            for attempt in range(1, times + 1):
                try:
                    return function(*args, **kwargs)
                except ConnectionError:
                    if attempt == times:
                        raise  # the last try failed too
            raise AssertionError("never reached")

        return wrapper

    return decorate


def demo_settings() -> None:
    answers = iter([ConnectionError("busy"), "Corolla is free"])

    @retry(times=3)
    def check_car() -> str:
        answer = next(answers)
        if isinstance(answer, ConnectionError):
            raise answer
        return answer

    print(check_car())


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Layers run from the outside in, so the order matters.
2. A layer can remember, count or retry, and not only add a price.
3. @decorator is function = decorator(function). Always use @wraps.
4. A decorator with settings needs one more level.
5. Retry only what is safe to do twice.

SYNTAX TO REMEMBER
    @wraps(function)
    def wrapper(*args, **kwargs): ...

    @retry(times=3)
    def check_car() -> str: ...
"""


if __name__ == "__main__":
    demos = [
        ("1. The order matters", demo_order),
        ("2. Behaviour, not only prices", demo_behaviour),
        ("3. Python's @ syntax", demo_python_syntax),
        ("4. A decorator with settings", demo_settings),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
