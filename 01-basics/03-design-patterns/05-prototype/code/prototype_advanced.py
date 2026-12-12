"""
PROTOTYPE: GO DEEPER
====================
Create a new object by copying a ready-made one.

Read after_prototype.py first. This file answers the next questions.

Key concepts:
1. Three kinds of copy             - a second name, a shallow copy and a deep copy
2. Not everything should be copied - a new id, and one shared photo
3. A shelf of prototypes           - ready-made packages, found by name
4. Frozen objects                  - nothing can change, so sharing is safe

How to run:
    python prototype_advanced.py
"""

from copy import copy, deepcopy
from dataclasses import dataclass, field, replace
from itertools import count


# =============================================================================
# 1. THREE KINDS OF COPY
# =============================================================================
"""
    new = old              no copy: two names for one object
    new = copy(old)        a new outer object, the same inner objects
    new = deepcopy(old)    everything is new, at every level
"""


@dataclass
class Package:
    car: str
    extras: list[str] = field(default_factory=list)


def demo_kinds_of_copy() -> None:
    old = Package("Corolla", ["gps"])
    name, shallow, deep = old, copy(old), deepcopy(old)
    old.car = "Defender"
    old.extras.append("child seat")
    print(name)  # both changes
    print(shallow)  # only the list changed, because it is shared
    print(deep)  # no change


# =============================================================================
# 2. NOT EVERYTHING SHOULD BE COPIED
# =============================================================================
"""
A copied booking needs its own id. And the photo is large and never changes,
so every copy can share it.

clone() is the place for such rules. With deepcopy alone, two bookings would
have the same id.
"""


_ids = count(1)


@dataclass(frozen=True)
class Photo:
    data: bytes


@dataclass
class Booking:
    car: str
    photo: Photo
    extras: list[str]
    id: int = field(default_factory=lambda: next(_ids))

    def clone(self) -> "Booking":
        return Booking(self.car, self.photo, list(self.extras))


def demo_custom_clone() -> None:
    first = Booking("Corolla", Photo(b"a large picture"), ["gps"])
    second = first.clone()
    print(first.id != second.id)
    print(first.photo is second.photo)
    print(first.extras is second.extras)


# =============================================================================
# 3. A SHELF OF PROTOTYPES
# =============================================================================
"""
Keep the ready-made objects in one place, and always hand out copies. Adding a
package is adding data, not a class. The staff can even do it while the app
is running.

It copies on the way in as well. Otherwise the caller could keep the original
and change it later.
"""


class PackageShelf:
    def __init__(self) -> None:
        self._packages: dict[str, Package] = {}

    def add(self, name: str, package: Package) -> None:
        self._packages[name] = deepcopy(package)

    def get(self, name: str) -> Package:
        if name not in self._packages:
            raise LookupError(f"No package called {name}")
        return deepcopy(self._packages[name])


def demo_shelf() -> None:
    shelf = PackageShelf()
    shelf.add("holiday", Package("Corolla", ["gps"]))
    shelf.get("holiday").extras.append("child seat")
    print(shelf.get("holiday").extras)


# =============================================================================
# 4. FROZEN OBJECTS
# =============================================================================
"""
The trouble with copies comes from inner objects that can change. If everything
is frozen, sharing is safe, and no deep copy is needed. replace() makes a
changed copy.

In Python this is often the best prototype.
"""


@dataclass(frozen=True)
class Offer:
    car: str
    days: int
    extras: tuple[str, ...] = ()


def demo_frozen() -> None:
    holiday = Offer("Corolla", 3, ("gps",))
    print(replace(holiday, days=5))
    print(holiday)


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. "=" never copies. copy() is shallow, deepcopy() is deep.
2. Use clone() when the copy needs new ids or shared parts.
3. Copy both on the way in and on the way out of a shelf.
4. With frozen objects, replace() is enough.

SYNTAX TO REMEMBER
    from copy import copy, deepcopy

    replace(offer, days=5)
"""


if __name__ == "__main__":
    demos = [
        ("1. Three kinds of copy", demo_kinds_of_copy),
        ("2. Not everything should be copied", demo_custom_clone),
        ("3. A shelf of prototypes", demo_shelf),
        ("4. Frozen objects", demo_frozen),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
