"""
LISKOV SUBSTITUTION: GO DEEPER
==============================
Code that works with the parent must also work with every child.

Read after_liskov_substitution.py first. Its child raised an error, which is easy
to see. This file is about children that break the promise more quietly.

Key concepts:
1. The input rule       - a child must not ask for more
2. The output rule      - a child must not give back less
3. The history rule     - a child must not allow changes the parent never allows
4. Square and rectangle - true in maths, wrong in code
5. A contract check     - run the same checks on every child

How to run:
    python liskov_substitution_advanced.py
"""

from dataclasses import dataclass, replace


# =============================================================================
# 1. THE INPUT RULE
# =============================================================================
"""
The parent accepts any rental of 1 day or more. A caller who read only the
parent will happily ask for 1 day.

    StrictInsurance    wants 3 days or more: breaks callers
    RelaxedInsurance   also accepts 0 days: safe, it only accepts more

A child may accept more than its parent, never less.
"""


class Insurance:
    """quote() works for any days >= 1 and returns a price >= 0."""

    def quote(self, days: int) -> int:
        if days < 1:
            raise ValueError("days must be at least 1")
        return days * 100


class StrictInsurance(Insurance):
    def quote(self, days: int) -> int:
        if days < 3:
            raise ValueError("days must be at least 3")  # breaks the promise
        return days * 80


class RelaxedInsurance(Insurance):
    def quote(self, days: int) -> int:
        return max(days, 0) * 90


def demo_input_rule() -> None:
    for insurance in [Insurance(), RelaxedInsurance(), StrictInsurance()]:
        try:
            print(type(insurance).__name__, insurance.quote(1))
        except ValueError as error:
            print(f"{type(insurance).__name__} ValueError: {error}")


# =============================================================================
# 2. THE OUTPUT RULE
# =============================================================================
"""
The parent always returns a list, which may be empty. QuietFinder returns None
when nothing is found, so len() and for loops fail in code far away from it.

A child may promise more about its result, such as a sorted list. It must not
promise less.

A type checker such as mypy finds this one, because the return type is wider
than the parent's. Python itself says nothing.
"""

FLEET = {"Corolla": ["KA02", "KA01"], "Defender": ["KA03"]}


class CarFinder:
    """find() returns a list of number plates. No match gives an empty list."""

    def find(self, model: str) -> list[str]:
        return list(FLEET.get(model, []))


class SortedFinder(CarFinder):
    def find(self, model: str) -> list[str]:
        return sorted(super().find(model))  # still a list: safe


class QuietFinder(CarFinder):
    def find(self, model: str) -> list[str] | None:  # type: ignore[override]
        return FLEET.get(model)  # None when missing: breaks the promise


def count_cars(finder: CarFinder, model: str) -> int:
    return len(finder.find(model))


def demo_output_rule() -> None:
    print(count_cars(SortedFinder(), "Swift"))
    try:
        count_cars(QuietFinder(), "Swift")
    except TypeError as error:
        print(f"TypeError: {error}")


# =============================================================================
# 3. THE HISTORY RULE
# =============================================================================
"""
An odometer never goes back. Service plans depend on it.

ResettableOdometer changes no parent method. It only adds reset(). It still
breaks the promise, because the number can now go down.

The trip meter is fine as a separate class, because it never promised that.
"""


class Odometer:
    """km never goes down."""

    def __init__(self) -> None:
        self._km = 0

    @property
    def km(self) -> int:
        return self._km

    def add(self, km: int) -> None:
        if km <= 0:
            raise ValueError("km must be positive")
        self._km += km


class ResettableOdometer(Odometer):
    def reset(self) -> None:
        self._km = 0  # breaks the promise


class TripMeter:
    """Makes no promise about going down, so reset() is safe here."""

    def __init__(self) -> None:
        self.km = 0

    def add(self, km: int) -> None:
        self.km += km

    def reset(self) -> None:
        self.km = 0


def demo_history_rule() -> None:
    meter = ResettableOdometer()
    meter.add(45_000)
    last_service = meter.km
    meter.reset()
    print(meter.km - last_service)  # -45000 km since the last service


# =============================================================================
# 4. SQUARE AND RECTANGLE
# =============================================================================
"""
In maths, a square is a rectangle. In code, it depends on what the class allows.

Bay lets you change one side and keep the other. SquareBay cannot do that, so
it is not a safe child.

The fix here is to allow no changes at all. FixedBay is frozen: widen() returns
a new FixedBay, and a square one is simply a bay with equal sides.
"""


class Bay:
    """A parking bay. Changing one side leaves the other side as it was."""

    def __init__(self, width: int, length: int) -> None:
        self._width = width
        self._length = length

    def set_width(self, width: int) -> None:
        self._width = width

    def set_length(self, length: int) -> None:
        self._length = length

    def area(self) -> int:
        return self._width * self._length


class SquareBay(Bay):
    def __init__(self, side: int) -> None:
        super().__init__(side, side)

    def set_width(self, width: int) -> None:
        self._width = self._length = width  # breaks the promise

    def set_length(self, length: int) -> None:
        self._width = self._length = length  # breaks the promise


def resize(bay: Bay) -> int:
    bay.set_width(3)
    bay.set_length(5)
    return bay.area()  # 15 for every safe child


@dataclass(frozen=True)
class FixedBay:
    width: int
    length: int

    @classmethod
    def square(cls, side: int) -> "FixedBay":
        return cls(side, side)

    def widen(self, metres: int) -> "FixedBay":
        return replace(self, width=self.width + metres)

    def area(self) -> int:
        return self.width * self.length


def demo_square() -> None:
    print(resize(Bay(2, 4)), resize(SquareBay(2)))
    print(FixedBay.square(4).widen(1).area())


# =============================================================================
# 5. A CONTRACT CHECK
# =============================================================================
"""
Write the parent's promise as one function, and run it on every child.

A new child then gets the checks for free. In pytest, use parametrize with a
list of the children.
"""


def check_insurance(insurance: Insurance) -> None:
    for days in (1, 2, 30):
        try:
            price = insurance.quote(days)
        except ValueError as error:
            raise AssertionError(f"refused days={days}") from error
        if price < 0:
            raise AssertionError(f"gave a negative price for days={days}")


def demo_contract_check() -> None:
    for insurance in [Insurance(), RelaxedInsurance(), StrictInsurance()]:
        try:
            check_insurance(insurance)
            print(type(insurance).__name__, "keeps the promise")
        except AssertionError as error:
            print(type(insurance).__name__, error)


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Accept at least what the parent accepts.
2. Return at least what the parent promises.
3. Do not allow a change that the parent never allows.
4. "Is a" in real life is not enough. Compare what the classes promise.
5. Test the promise once, and run the test on every child.

SYNTAX TO REMEMBER
    @pytest.mark.parametrize("insurance", [Insurance(), RelaxedInsurance()])
    def test_keeps_the_promise(insurance: Insurance) -> None: ...
"""


if __name__ == "__main__":
    demos = [
        ("1. The input rule", demo_input_rule),
        ("2. The output rule", demo_output_rule),
        ("3. The history rule", demo_history_rule),
        ("4. Square and rectangle", demo_square),
        ("5. A contract check", demo_contract_check),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
