"""
OBSERVER: GO DEEPER
===================
Others sign up for news, and the subject tells everyone on its list.

Read after_observer.py first. This file answers the next questions.

Key concepts:
1. Functions, and signing off - watch() returns a way to stop
2. One broken watcher         - the others must still get the news
3. Forgotten watchers         - weak references let objects go
4. An event bus               - senders and watchers do not know each other

How to run:
    python observer_advanced.py
"""

import weakref
from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass


# =============================================================================
# 1. FUNCTIONS, AND SIGNING OFF
# =============================================================================
"""
A watcher with one method can be a function. watch() returns another function
that signs it off, so the caller does not have to keep the watcher.

give_back() loops over a copy of the list. A watcher may sign off while it is
being told, and changing a list during a loop skips items.
"""


Listener = Callable[[str], None]


class Car:
    def __init__(self, model: str) -> None:
        self.model = model
        self._listeners: list[Listener] = []

    def watch(self, listener: Listener) -> Callable[[], None]:
        self._listeners.append(listener)

        def stop() -> None:
            if listener in self._listeners:  # calling stop() twice is fine
                self._listeners.remove(listener)

        return stop

    def give_back(self) -> None:
        for listener in list(self._listeners):
            listener(self.model)


def demo_functions() -> None:
    car = Car("Corolla")
    stop = car.watch(lambda model: print(f"{model} is free"))
    car.give_back()
    stop()
    car.give_back()  # nobody is listening now


# =============================================================================
# 2. ONE BROKEN WATCHER
# =============================================================================
"""
If the website is down, its watcher raises an error, and the watchers after it
hear nothing.

Here every watcher is called, and the errors are collected. Then the caller
gets all of them at once, because hiding them would be worse.

ExceptionGroup needs Python 3.11 or newer.
"""


class CarefulCar(Car):
    def give_back(self) -> None:
        errors: list[Exception] = []
        for listener in list(self._listeners):
            try:
                listener(self.model)
            except Exception as error:
                errors.append(error)
        if errors:
            raise ExceptionGroup("some watchers failed", errors)


def broken(model: str) -> None:
    raise ConnectionError("the website is down")


def demo_broken_watcher() -> None:
    car = CarefulCar("Corolla")
    car.watch(broken)
    car.watch(lambda model: print(f"screen: {model}"))
    try:
        car.give_back()
    except* ConnectionError as group:
        print(f"{len(group.exceptions)} watcher failed")


# =============================================================================
# 3. FORGOTTEN WATCHERS
# =============================================================================
"""
A car keeps its watchers alive. If a screen is closed but never signs off, it
stays in memory and is still called.

A WeakSet does not keep its items alive. When nobody else uses the screen, it
leaves the set by itself. Signing off clearly is still better. This is a
safety net.

A WeakSet has no fixed order, and it cannot hold lambdas in a useful way: they
disappear at once.
"""


class Screen:
    def __init__(self) -> None:
        self.shown: list[str] = []

    def car_is_free(self, model: str) -> None:
        self.shown.append(model)


class ForgetfulCar:
    def __init__(self, model: str) -> None:
        self.model = model
        self._screens: weakref.WeakSet[Screen] = weakref.WeakSet()

    def watch(self, screen: Screen) -> None:
        self._screens.add(screen)

    def give_back(self) -> int:
        screens = list(self._screens)
        for screen in screens:
            screen.car_is_free(self.model)
        return len(screens)


def demo_weak_references() -> None:
    car = ForgetfulCar("Corolla")
    screen = Screen()
    car.watch(screen)
    print(car.give_back())
    del screen  # closed, and it never signed off
    print(car.give_back())


# =============================================================================
# 4. AN EVENT BUS
# =============================================================================
"""
With many cars, signing up at each one is tiring. An event bus sits between
them. Watchers sign up for a kind of event, and anyone can publish one.

The event is a small frozen object, so a watcher gets all the facts and cannot
change them for the others.

The cost: it is harder to see who reacts to what. This bus also works inside
one process only. Between servers, use a message system such as RabbitMQ.
"""


@dataclass(frozen=True)
class CarReturned:
    model: str
    km: int


@dataclass(frozen=True)
class CarDamaged:
    model: str


class EventBus:
    def __init__(self) -> None:
        self._handlers: dict[type, list[Callable]] = defaultdict(list)

    def on(self, event_type: type, handler: Callable) -> None:
        self._handlers[event_type].append(handler)

    def publish(self, event: object) -> None:
        for handler in list(self._handlers.get(type(event), [])):
            handler(event)


def demo_event_bus() -> None:
    bus = EventBus()
    bus.on(CarReturned, lambda event: print(f"{event.model} back after {event.km} km"))
    bus.publish(CarReturned("Corolla", 120))
    bus.publish(CarDamaged("Defender"))  # nobody signed up for this one


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Return a stop function from watch().
2. Loop over a copy of the list.
3. One broken watcher must not stop the others, and must not be hidden.
4. Sign off, or use weak references as a safety net.
5. Use an event bus for many senders, and a message system between servers.

SYNTAX TO REMEMBER
    for listener in list(self._listeners):
        listener(self.model)

    weakref.WeakSet()
"""


if __name__ == "__main__":
    demos = [
        ("1. Functions, and signing off", demo_functions),
        ("2. One broken watcher", demo_broken_watcher),
        ("3. Forgotten watchers", demo_weak_references),
        ("4. An event bus", demo_event_bus),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
