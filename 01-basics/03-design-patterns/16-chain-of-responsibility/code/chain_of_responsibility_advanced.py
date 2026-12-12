"""
CHAIN OF RESPONSIBILITY: GO DEEPER
==================================
Handlers in a line: each one handles the request, or passes it on.

Read after_chain_of_responsibility.py first. This file answers the next questions.

Key concepts:
1. A list of functions    - the short Python version
2. Checks before the work - stop at the first problem, or collect them all
3. Middleware             - each layer runs before and after the next one

How to run:
    python chain_of_responsibility_advanced.py
"""

from collections.abc import Callable
from dataclasses import dataclass


# =============================================================================
# 1. A LIST OF FUNCTIONS
# =============================================================================
"""
The links between the objects are not needed. Put the handlers in a list, and
stop at the first one that answers. None means "not me, ask the next one".

The order is easy to see, and a handler can be added in the middle.
"""


Handler = Callable[[str], str | None]


def opening_hours(question: str) -> str | None:
    return "We open at 9" if "open" in question else None


def prices(question: str) -> str | None:
    return "From 400 per day" if "price" in question else None


def ask(question: str, handlers: list[Handler]) -> str:
    for handler in handlers:
        answer = handler(question)
        if answer is not None:
            return answer
    return "A person will call you back"  # the end of the chain


def demo_list() -> None:
    handlers: list[Handler] = [opening_hours, prices]
    print(ask("when do you open?", handlers))
    print(ask("what is the price?", handlers))
    print(ask("do you sell boats?", handlers))


# =============================================================================
# 2. CHECKS BEFORE THE WORK
# =============================================================================
"""
Before a booking, several checks must pass. There are two kinds of chain:

    stop at the first problem    fast, and later checks can trust earlier ones
    collect every problem        better for a form: the user fixes all at once

Put the cheap checks first, and the slow ones, such as a database call, last.
"""


@dataclass(frozen=True)
class Request:
    age: int
    has_licence: bool
    days: int


Check = Callable[[Request], str | None]  # the problem, or None if fine


def check_age(request: Request) -> str | None:
    return "You must be 18 or older" if request.age < 18 else None


def check_licence(request: Request) -> str | None:
    return None if request.has_licence else "A licence is needed"


def check_days(request: Request) -> str | None:
    return "Choose at least 1 day" if request.days < 1 else None


CHECKS: list[Check] = [check_age, check_licence, check_days]


def first_problem(request: Request, checks: list[Check]) -> str | None:
    return next((p for check in checks if (p := check(request)) is not None), None)


def all_problems(request: Request, checks: list[Check]) -> list[str]:
    return [p for check in checks if (p := check(request)) is not None]


def demo_checks() -> None:
    request = Request(age=16, has_licence=False, days=2)
    print(first_problem(request, CHECKS))
    print(all_problems(request, CHECKS))


# =============================================================================
# 3. MIDDLEWARE
# =============================================================================
"""
Web frameworks such as Django pass each request through a chain of layers. A
layer can answer itself, or call the next one and then work on the answer.

build() connects the layers from the last to the first, so the first one in
the list runs first.
"""


View = Callable[[str], str]
Layer = Callable[[str, View], str]


def log_layer(user: str, call_next: View) -> str:
    print(f"request from {user or 'nobody'}")
    answer = call_next(user)
    print(f"answer: {answer}")
    return answer


def login_layer(user: str, call_next: View) -> str:
    if not user:
        return "please log in"  # stops here: the page never runs
    return call_next(user)


def bookings_page(user: str) -> str:
    return f"bookings of {user}"


def build(layers: list[Layer], page: View) -> View:
    view = page
    for layer in reversed(layers):
        # layer=layer and inner=view save the values of this round
        view = lambda user, layer=layer, inner=view: layer(user, inner)  # noqa: E731
    return view


def demo_middleware() -> None:
    view = build([log_layer, login_layer], bookings_page)
    view("Asha")
    view("")


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. A list of functions is the simplest chain.
2. Stop at the first problem, or collect them all. Choose on purpose.
3. Middleware can work before and after the next layer.
4. Always give an answer at the end of the chain.

SYNTAX TO REMEMBER
    for handler in handlers:
        answer = handler(question)
        if answer is not None:
            return answer

    [p for check in checks if (p := check(request)) is not None]
"""


if __name__ == "__main__":
    demos = [
        ("1. A list of functions", demo_list),
        ("2. Checks before the work", demo_checks),
        ("3. Middleware", demo_middleware),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
