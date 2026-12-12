"""
DEPENDENCY INVERSION: GO DEEPER
===============================
Important code should not depend on details. Both should depend on an
interface.

Read after_dependency_inversion.py first. This file answers the next questions.

Key concepts:
1. Inversion and injection - one is the goal, the other is a way to reach it
2. Adapters                - fit an outside library to your interface
3. One place to build      - create and connect the objects at the start
4. Time is a dependency    - pass in the clock, so tests do not wait
5. A fallback sender       - add behaviour without editing the service
6. When not to             - some details are fine to use directly

How to run:
    python dependency_inversion_advanced.py
"""

from collections.abc import Callable
from datetime import datetime, timedelta
from typing import Protocol


# =============================================================================
# 1. INVERSION AND INJECTION
# =============================================================================
"""
    dependency inversion    the goal: depend on an interface that you own
    dependency injection    a way to do it: receive the object, do not build it

You can inject without inverting. A service that receives an SmsSender, and
says so in its type, is easier to test but still tied to SMS.

What is inverted? Without the interface, the service depends on the SMS code.
With it, the SMS code must fit an interface written for the service. The arrow
now points the other way.

    before:  RentalService --> SmsSender
    after:   RentalService --> Sender <.. SmsSender

Ways to inject:
    constructor    the object always needs it: the usual choice
    parameter      only one method needs it
"""


class Sender(Protocol):
    def send(self, phone: str, text: str) -> None: ...


class PrintSender:
    def send(self, phone: str, text: str) -> None:
        print(f"To {phone}: {text}")


class RentalService:
    def __init__(self, sender: Sender) -> None:
        self._sender = sender  # constructor: used by every method

    def book(self, phone: str, car: str) -> None:
        self._sender.send(phone, f"{car} is booked")


def remind(phone: str, sender: Sender) -> None:
    """Parameter: needed for this one call."""
    sender.send(phone, "Please return the car today")


def demo_injection() -> None:
    RentalService(PrintSender()).book("9000000001", "Corolla")
    remind("9000000001", PrintSender())


# =============================================================================
# 2. ADAPTERS
# =============================================================================
"""
An outside library does not know your interface. CloudMessages stands in for
one: its method has another name, and it wants the country code.

Do not change your interface to look like the library. Write an adapter, a
small class that fits your interface and calls the library. If you change the
library later, only the adapter changes.
"""


class CloudMessages:
    """Pretend this comes from a library, so we cannot edit it."""

    def __init__(self) -> None:
        self.outbox: list[dict[str, str]] = []

    def push_message(self, payload: dict[str, str]) -> None:
        self.outbox.append(payload)


class CloudSender:
    def __init__(self, cloud: CloudMessages) -> None:
        self._cloud = cloud

    def send(self, phone: str, text: str) -> None:
        self._cloud.push_message({"to": f"+91{phone}", "body": text})


def demo_adapter() -> None:
    cloud = CloudMessages()
    RentalService(CloudSender(cloud)).book("9000000001", "Defender")
    print(cloud.outbox)


# =============================================================================
# 3. ONE PLACE TO BUILD
# =============================================================================
"""
Somebody must still choose the real classes. Do it once, where the app starts.
This place is often called the composition root.

build_service() is the only code that knows every class. The rest of the app
receives what it needs. Plain Python is enough, with no framework.
"""


def build_service(channel: str) -> RentalService:
    senders: dict[str, Callable[[], Sender]] = {
        "print": PrintSender,
        "cloud": lambda: CloudSender(CloudMessages()),
    }
    if channel not in senders:
        raise ValueError(f"Unknown channel: {channel}")
    return RentalService(senders[channel]())


def demo_one_place() -> None:
    build_service("print").book("9000000001", "Corolla")
    try:
        build_service("pigeon")
    except ValueError as error:
        print(f"ValueError: {error}")


# =============================================================================
# 4. TIME IS A DEPENDENCY
# =============================================================================
"""
Code that calls datetime.now() inside gives a new answer each time, so it is
hard to test. The clock is a detail too: pass it in.

The default is the real clock, so normal code does not have to mention it.
The same idea works for random numbers and generated ids.
"""


class CarHold:
    """Keeps a car for a customer for 10 minutes."""

    def __init__(self, now: Callable[[], datetime] = datetime.now) -> None:
        self._now = now
        self._ends = now() + timedelta(minutes=10)

    def is_active(self) -> bool:
        return self._now() < self._ends


class FakeClock:
    def __init__(self) -> None:
        self.time = datetime(2026, 1, 1, 9, 0)

    def __call__(self) -> datetime:
        return self.time


def demo_clock() -> None:
    clock = FakeClock()
    hold = CarHold(now=clock)
    print(hold.is_active())
    clock.time += timedelta(minutes=10)  # ten minutes pass at once
    print(hold.is_active())


# =============================================================================
# 5. A FALLBACK SENDER
# =============================================================================
"""
If SMS is down, try WhatsApp. RentalService does not need to know about this.
FallbackSender is also a Sender, and it holds other senders.

Only ConnectionError moves on to the next sender. Any other error is a bug,
and hiding it would be worse.
"""


class BrokenSender:
    def send(self, phone: str, text: str) -> None:
        raise ConnectionError("the SMS service is down")


class FallbackSender:
    def __init__(self, *senders: Sender) -> None:
        self._senders = senders

    def send(self, phone: str, text: str) -> None:
        for sender in self._senders:
            try:
                sender.send(phone, text)
                return
            except ConnectionError:
                continue  # this one is down: try the next
        raise ConnectionError("no sender is working")


def demo_fallback() -> None:
    sender = FallbackSender(BrokenSender(), PrintSender())
    RentalService(sender).book("9000000001", "Corolla")


# =============================================================================
# 6. WHEN NOT TO
# =============================================================================
"""
Every interface is one more thing to read. Use one when the detail is slow,
outside your control, or likely to be swapped:

    yes    databases, messages, payments, files, the clock
    no     list, dict, math, your own small value classes

rent_total() uses sum() directly. Nobody will ever swap sum().
"""


def rent_total(days: list[int], rate: int) -> int:
    return sum(days) * rate


def demo_when_not_to() -> None:
    print(rent_total([2, 3], rate=500))


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Inversion is the goal. Injection is how the object arrives.
2. Own the interface, and adapt the library to it.
3. Build the real objects in one place, where the app starts.
4. Pass in the clock, random numbers and ids.
5. Add behaviour by wrapping a sender, not by editing the service.
6. Use simple, stable code directly.

SYNTAX TO REMEMBER
    class RentalService:
        def __init__(self, sender: Sender) -> None: ...

    def __init__(self, now: Callable[[], datetime] = datetime.now) -> None: ...
"""


if __name__ == "__main__":
    demos = [
        ("1. Inversion and injection", demo_injection),
        ("2. Adapters", demo_adapter),
        ("3. One place to build", demo_one_place),
        ("4. Time is a dependency", demo_clock),
        ("5. A fallback sender", demo_fallback),
        ("6. When not to", demo_when_not_to),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
