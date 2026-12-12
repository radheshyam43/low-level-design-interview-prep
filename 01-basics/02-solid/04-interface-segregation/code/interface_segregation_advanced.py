"""
INTERFACE SEGREGATION: GO DEEPER
================================
Do not make code depend on methods it does not use.

Read after_interface_segregation.py first. This file answers the next questions.

Key concepts:
1. The caller decides   - an interface lists what one caller needs
2. Read and write       - give most code the read side only
3. Joining interfaces   - build a bigger one from small ones
4. Big library classes  - ask for one method of a class you cannot change
5. How small is right?  - group the methods that are used together

How to run:
    python interface_segregation_advanced.py
"""

from dataclasses import dataclass
from typing import Protocol


# =============================================================================
# 1. THE CALLER DECIDES
# =============================================================================
"""
Do not start from the class and list its methods. Start from the caller, and
list what it uses.

service_is_due() needs only the km. So it works with a car, a van, or a small
fake in a test, and none of them must have a price or a colour.

In a Protocol, a @property means "can be read". A frozen dataclass fits it.
"""


class HasKm(Protocol):
    @property
    def km(self) -> int: ...


@dataclass(frozen=True)
class Car:
    model: str
    km: int
    price_per_day: int


@dataclass(frozen=True)
class Van:
    km: int


def service_is_due(vehicle: HasKm) -> bool:
    return vehicle.km >= 10_000


def demo_caller_decides() -> None:
    print(service_is_due(Car("Corolla", km=12_000, price_per_day=500)))
    print(service_is_due(Van(km=4_000)))


# =============================================================================
# 2. READ AND WRITE
# =============================================================================
"""
The website only shows cars. The admin page also adds them. If both receive
the same big interface, the website could add cars by mistake.

Give each one its own side. The same Fleet object serves both.

This is a promise for people and type checkers. Python does not block the
call when the code runs. For real protection, pass a read-only object.
"""


class FleetReader(Protocol):
    def available(self) -> tuple[str, ...]: ...


class FleetWriter(Protocol):
    def add(self, model: str) -> None: ...


class Fleet:
    def __init__(self) -> None:
        self._models: list[str] = []

    def available(self) -> tuple[str, ...]:
        return tuple(self._models)

    def add(self, model: str) -> None:
        self._models.append(model)


def show_on_website(fleet: FleetReader) -> str:
    return ", ".join(fleet.available()) or "No cars today"


def buy_car(fleet: FleetWriter, model: str) -> None:
    fleet.add(model)


def demo_read_and_write() -> None:
    fleet = Fleet()
    print(show_on_website(fleet))
    buy_car(fleet, "Corolla")
    buy_car(fleet, "Defender")
    print(show_on_website(fleet))


# =============================================================================
# 3. JOINING INTERFACES
# =============================================================================
"""
Some code really needs both sides. Join the small interfaces, and do not
write the methods again.

Protocol must be listed again as a parent. Without it, FleetStore would be a
normal class, and Fleet would not match it.
"""


class FleetStore(FleetReader, FleetWriter, Protocol):
    """Can be read and changed."""


def add_if_missing(fleet: FleetStore, model: str) -> bool:
    if model in fleet.available():
        return False
    fleet.add(model)
    return True


def demo_joining() -> None:
    fleet = Fleet()
    print(add_if_missing(fleet, "Corolla"), add_if_missing(fleet, "Corolla"))


# =============================================================================
# 4. BIG LIBRARY CLASSES
# =============================================================================
"""
A class from a library may have fifty methods. You cannot split it, but your
code does not have to depend on all fifty.

BigMapLibrary stands in for such a class. trip_cost() asks for one method,
and a test can pass a class with that one method.
"""


class BigMapLibrary:
    def distance_km(self, start: str, end: str) -> int:
        return 150

    def draw_map(self) -> str:
        return "map"

    def traffic(self) -> str:
        return "heavy"


class MeasuresDistance(Protocol):
    def distance_km(self, start: str, end: str) -> int: ...


def trip_cost(maps: MeasuresDistance, start: str, end: str) -> int:
    return maps.distance_km(start, end) * 12


def demo_library() -> None:
    print(trip_cost(BigMapLibrary(), "Pune", "Mumbai"))


# =============================================================================
# 5. HOW SMALL IS RIGHT?
# =============================================================================
"""
One method per interface is not the goal. Group the methods that a caller
uses together.

Opening and closing belong together: code that opens a gate must also close
it. Splitting them into Opens and Closes would help nobody.

    always used together              one interface
    some callers use only a part      split it
    some classes cannot do a part     split it
"""


class Gate(Protocol):
    def open(self) -> None: ...

    def close(self) -> None: ...


class LoggingGate:
    def __init__(self) -> None:
        self.log: list[str] = []

    def open(self) -> None:
        self.log.append("open")

    def close(self) -> None:
        self.log.append("close")


def let_car_out(gate: Gate) -> None:
    gate.open()
    gate.close()


def demo_how_small() -> None:
    gate = LoggingGate()
    let_car_out(gate)
    print(gate.log)


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Write an interface for the caller, not for the class.
2. Give code the read side only, unless it must change things.
3. Join small interfaces when a caller needs both.
4. Use a small Protocol in front of a big library class.
5. Keep methods together when they are always used together.

SYNTAX TO REMEMBER
    class HasKm(Protocol):
        @property
        def km(self) -> int: ...

    class FleetStore(FleetReader, FleetWriter, Protocol): ...
"""


if __name__ == "__main__":
    demos = [
        ("1. The caller decides", demo_caller_decides),
        ("2. Read and write", demo_read_and_write),
        ("3. Joining interfaces", demo_joining),
        ("4. Big library classes", demo_library),
        ("5. How small is right?", demo_how_small),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
