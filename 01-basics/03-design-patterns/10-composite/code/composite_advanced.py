"""
COMPOSITE: GO DEEPER
====================
Treat one item and a group of items in the same way.

Read after_composite.py first. This file answers the next questions.

Key concepts:
1. Walk the tree once       - many questions, one loop
2. Show the tree            - the depth is passed down
3. No loops in the tree     - a group must never contain itself
4. Where does add() belong? - in the group, or in both

How to run:
    python composite_advanced.py
"""

from collections.abc import Iterator
from dataclasses import dataclass


# =============================================================================
# 1. WALK THE TREE ONCE
# =============================================================================
"""
Adding a method for every question (count, value, oldest car) fills the
classes. Write one method that gives every car, and answer the questions with
sum, max or a filter outside.

"yield from" passes on everything that the inner walk gives.
"""


@dataclass(frozen=True)
class Car:
    model: str
    value: int

    def cars(self) -> Iterator["Car"]:
        yield self


class Group:
    def __init__(self, name: str, items: list["Car | Group"]) -> None:
        self.name = name
        self.items = tuple(items)

    def cars(self) -> Iterator[Car]:
        for item in self.items:
            yield from item.cars()


def small_company() -> Group:
    pune = Group("Pune", [Car("Corolla", 15), Car("Defender", 90)])
    mumbai = Group("Mumbai", [Car("Swift", 8)])
    return Group("Company", [Group("West", [pune, mumbai]), Group("North", [])])


def demo_walk() -> None:
    company = small_company()
    print(sum(car.value for car in company.cars()))
    print(max(company.cars(), key=lambda car: car.value).model)


# =============================================================================
# 2. SHOW THE TREE
# =============================================================================
"""
Some work needs to know the level. Pass it as a parameter, and add one for
each step down.

This uses a function outside the classes. It must ask "is it a group?", which
is fine for drawing: drawing is not the tree's own job.
"""


def draw(item: Car | Group, depth: int = 0) -> Iterator[str]:
    space = "  " * depth
    if isinstance(item, Car):
        yield f"{space}- {item.model}"
        return
    yield f"{space}{item.name}"
    for child in item.items:
        yield from draw(child, depth + 1)


def demo_draw() -> None:
    print("\n".join(draw(small_company())))


# =============================================================================
# 3. NO LOOPS IN THE TREE
# =============================================================================
"""
If West contains Pune, and Pune contains West, then counting never ends, and
Python raises RecursionError.

In section 1 the items are fixed when the group is created, so a loop cannot
be made. If groups can change later, check before adding.

The parent link also stops one item from sitting in two groups.
"""


class Branch:
    def __init__(self, name: str) -> None:
        self.name = name
        self.parent: Branch | None = None
        self._children: list[Branch] = []

    @property
    def children(self) -> tuple["Branch", ...]:
        return tuple(self._children)

    def add(self, child: "Branch") -> None:
        if child.parent is not None:
            raise ValueError(f"{child.name} already belongs to {child.parent.name}")
        above: Branch | None = self
        while above is not None:  # walk up: is the child one of my parents?
            if above is child:
                raise ValueError(f"{child.name} would contain itself")
            above = above.parent
        child.parent = self
        self._children.append(child)


def demo_no_loops() -> None:
    west, pune = Branch("West"), Branch("Pune")
    west.add(pune)
    try:
        pune.add(west)
    except ValueError as error:
        print(f"ValueError: {error}")


# =============================================================================
# 4. WHERE DOES ADD() BELONG?
# =============================================================================
"""
    only in Group     a Car has no add(), so a wrong call fails early
    in the parent     car and group look the same, but Car.add() must fail

The first is safer, and is what this lesson uses. The second breaks Liskov
substitution, because a Car cannot keep the promise.
"""


def add_to_first_group(items: list[Car | Branch], new: Branch) -> bool:
    for item in items:
        if isinstance(item, Branch):
            item.add(new)
            return True
    return False


def demo_where_add_belongs() -> None:
    print(hasattr(Car("Corolla", 15), "add"), hasattr(Branch("Pune"), "add"))
    print(add_to_first_group([Car("Corolla", 15), Branch("Pune")], Branch("Airport")))


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. One walk method answers many questions.
2. Pass the depth down when the level matters.
3. Check for loops if groups can change.
4. Keep add() only in the group.

SYNTAX TO REMEMBER
    def cars(self) -> Iterator[Car]:
        for item in self.items:
            yield from item.cars()
"""


if __name__ == "__main__":
    demos = [
        ("1. Walk the tree once", demo_walk),
        ("2. Show the tree", demo_draw),
        ("3. No loops in the tree", demo_no_loops),
        ("4. Where does add() belong?", demo_where_add_belongs),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
