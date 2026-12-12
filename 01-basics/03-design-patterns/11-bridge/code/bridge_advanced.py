"""
BRIDGE: GO DEEPER
=================
Two things that vary on their own become two families, joined by one field.

Read after_bridge.py first. This file answers the next questions.

Key concepts:
1. Each side with its own rules - a channel limit does not touch the messages
2. The shorter Python version   - functions on both sides
3. Bridge and its neighbours    - the purpose is different

How to run:
    python bridge_advanced.py
"""

from abc import ABC, abstractmethod
from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol


# =============================================================================
# 1. EACH SIDE WITH ITS OWN RULES
# =============================================================================
"""
Real channels differ: an SMS is short, an email has a subject. Those rules
stay on the channel side. The message gives its parts, and the channel decides
how to show them.

If messages had to know about limits, the two families would be tied again.
"""


@dataclass(frozen=True)
class Content:
    title: str
    body: str


class Channel(Protocol):
    def deliver(self, content: Content) -> str: ...


class ShortSms:
    LIMIT = 30

    def deliver(self, content: Content) -> str:
        text = content.body
        if len(text) > self.LIMIT:
            text = text[: self.LIMIT - 3] + "..."
        return f"SMS: {text}"


class Email:
    def deliver(self, content: Content) -> str:
        return f"Email [{content.title}] {content.body}"


class Message(ABC):
    def __init__(self, channel: Channel) -> None:
        self._channel = channel

    @abstractmethod
    def content(self) -> Content: ...

    def send(self) -> str:
        return self._channel.deliver(self.content())


class DamageNotice(Message):
    def content(self) -> Content:
        return Content("Damage", "We found a scratch on the left door")


def demo_own_rules() -> None:
    print(DamageNotice(ShortSms()).send())
    print(DamageNotice(Email()).send())


# =============================================================================
# 2. THE SHORTER PYTHON VERSION
# =============================================================================
"""
If a side has only one method, a function can replace the class. The bridge is
then simply two functions that are joined by a third.
"""


Write = Callable[[str], str]
Deliver = Callable[[str], str]


def reminder(name: str) -> str:
    return f"{name}, return the car today"


def by_sms(text: str) -> str:
    return f"SMS: {text}"


def by_email(text: str) -> str:
    return f"Email: {text}"


def send(write: Write, deliver: Deliver, name: str) -> str:
    return deliver(write(name))


def demo_functions() -> None:
    for deliver in [by_sms, by_email]:
        print(send(reminder, deliver, "Asha"))


# =============================================================================
# 3. BRIDGE AND ITS NEIGHBOURS
# =============================================================================
"""
    bridge      planned early: two families that both grow
    strategy    one class, and one rule that can be swapped
    adapter     added later, so that two finished sides fit

The code of a bridge and a strategy looks the same: an object that holds
another one. Ask how many sides vary. Two sides: bridge. One side: strategy.

The families can also differ in what they offer. Below, Car and Van use the
engine in their own way, and both engines work in both.
"""


class Engine(Protocol):
    def pull(self, kg: int) -> str: ...


class Diesel:
    def pull(self, kg: int) -> str:
        return f"diesel pulls {kg} kg"


class Electric:
    def pull(self, kg: int) -> str:
        return f"electric pulls {kg} kg"


class Car:
    def __init__(self, engine: Engine) -> None:
        self._engine = engine

    def trip(self, people: int) -> str:
        return self._engine.pull(1200 + people * 70)


class Van:
    def __init__(self, engine: Engine) -> None:
        self._engine = engine

    def delivery(self, boxes: int) -> str:
        return self._engine.pull(2000 + boxes * 20)


def demo_neighbours() -> None:
    print(Car(Electric()).trip(people=4))
    print(Van(Diesel()).delivery(boxes=10))


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Keep each side's rules on its own side.
2. Pass plain content between the two sides.
3. Use functions when a side has one method.
4. Two sides vary: bridge. One side varies: strategy.

SYNTAX TO REMEMBER
    class Message(ABC):
        def __init__(self, channel: Channel) -> None:
            self._channel = channel
"""


if __name__ == "__main__":
    demos = [
        ("1. Each side with its own rules", demo_own_rules),
        ("2. The shorter Python version", demo_functions),
        ("3. Bridge and its neighbours", demo_neighbours),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
