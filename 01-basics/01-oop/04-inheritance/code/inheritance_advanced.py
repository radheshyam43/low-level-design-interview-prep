"""
INHERITANCE: GO DEEPER
======================
Inheritance = a child class reuses, extends or changes its parent's behaviour.

Read after_inheritance.py first. This file answers the questions that come next.

Key concepts:
1. Extending a parent   - super() in __init__ and in methods
2. MRO and the diamond  - the order in which Python searches classes
3. Mixins               - small reusable abilities
4. __init_subclass__    - the parent notices every new child (and metaclasses)
5. Liskov substitution  - a child must keep its parent's promises
6. Fragile base class   - why inheritance couples classes tightly

How to run:
    python inheritance_advanced.py
"""


# =============================================================================
# 1. EXTENDING A PARENT
# =============================================================================
"""
A child can add data and steps, and still use the parent's work.

    super().__init__(...)   runs the parent's setup first
    super().method(...)     uses the parent's result inside the child's

This chain has three levels. More than two or three is hard to follow.
"""


class Car:
    def __init__(self, model: str) -> None:
        self.model = model

    def rent(self, days: int) -> int:
        return days * 1000


class Suv(Car):
    def __init__(self, model: str, seats: int) -> None:
        super().__init__(model)  # without this, self.model would not exist
        self.seats = seats

    def rent(self, days: int) -> int:
        return super().rent(days) + days * 500  # bigger car, extra per day


class LuxurySuv(Suv):
    def rent(self, days: int) -> int:
        return super().rent(days) * 2


def demo_extending() -> None:
    car = LuxurySuv("Defender", 7)
    print(car.model, car.rent(10))  # (10000 + 5000) * 2
    print(isinstance(car, Car), issubclass(LuxurySuv, Suv))


# =============================================================================
# 2. MRO AND THE DIAMOND PROBLEM
# =============================================================================
"""
        Step
       /    \\
     Log    Sms
       \\    /
      FullStep

FullStep has two parents that share a grandparent. Which method runs first?
Python builds one list, the Method Resolution Order (MRO):

    FullStep, Log, Sms, Step, object

super() means "the next class in this list", not always the direct parent.
So Log's super() calls Sms here, and Step runs only once.
"""


class Step:
    def run(self) -> list[str]:
        return ["step"]


class Log(Step):
    def run(self) -> list[str]:
        return ["log", *super().run()]


class Sms(Step):
    def run(self) -> list[str]:
        return ["sms", *super().run()]


class FullStep(Log, Sms):
    pass


def demo_mro() -> None:
    print([cls.__name__ for cls in FullStep.__mro__])
    print(FullStep().run())  # ['log', 'sms', 'step']
    try:
        # Step before its own child Log: no consistent order exists
        type("Broken", (Step, Log), {})
    except TypeError:
        print("TypeError: no consistent order")


# =============================================================================
# 3. MIXINS
# =============================================================================
"""
A mixin is a small class that adds one ability. It is not meant to be used
alone, and normally goes before the main parent.

Keep mixins small. If one needs a lot of data, use composition instead.
"""


class JsonMixin:
    """Adds to_dict() to any class that keeps its data in attributes."""

    def to_dict(self) -> dict[str, object]:
        return dict(vars(self))


class RatingMixin:
    """Adds ratings. Cooperative: passes other arguments to the next class."""

    def __init__(self, *args: object, **kwargs: object) -> None:
        super().__init__(*args, **kwargs)
        self.ratings: list[int] = []

    def rate(self, stars: int) -> None:
        self.ratings.append(stars)


class RatedCar(JsonMixin, RatingMixin, Car):
    pass


def demo_mixins() -> None:
    car = RatedCar("Corolla")
    car.rate(5)
    print(car.to_dict())


# =============================================================================
# 4. __init_subclass__: A REGISTRY OF CHILDREN
# =============================================================================
"""
Python calls __init_subclass__ on the parent each time a child class is
defined. Here every body type registers itself, so create() needs no if chain.

The child's module must be imported, or Python never runs its definition.

A metaclass can do this too. A metaclass is the class of a class: an object
is made by its class, and a class is made by its metaclass, normally type.
Prefer __init_subclass__. Metaclasses are harder to read, and two parents with
unrelated metaclasses cannot be combined.
"""


class BodyType:
    _kinds: dict[str, type["BodyType"]] = {}

    def __init_subclass__(cls, *, kind: str, **kwargs: object) -> None:
        super().__init_subclass__(**kwargs)
        if kind in BodyType._kinds:
            raise ValueError(f"{kind} is already registered")
        BodyType._kinds[kind] = cls

    @classmethod
    def create(cls, kind: str) -> "BodyType":
        try:
            return cls._kinds[kind]()
        except KeyError:
            raise ValueError(f"Unknown body type: {kind}") from None


class Hatchback(BodyType, kind="hatchback"):
    pass


class Sedan(BodyType, kind="sedan"):
    pass


class RegistryMeta(type):
    """The same idea with a metaclass: runs when a class is created."""

    names: list[str] = []

    def __init__(cls, name: str, bases: tuple[type, ...], namespace: dict[str, object]) -> None:
        super().__init__(name, bases, namespace)
        if bases:  # skip the first parent itself
            RegistryMeta.names.append(name)


class Report(metaclass=RegistryMeta):
    pass


class FuelReport(Report):
    pass


def demo_init_subclass() -> None:
    print(type(Report).__name__, RegistryMeta.names)
    print(type(BodyType.create("hatchback")).__name__)
    try:
        BodyType.create("rocket")
    except ValueError as error:
        print(f"ValueError: {error}")


# =============================================================================
# 5. LISKOV SUBSTITUTION
# =============================================================================
"""
Code written for the parent must also work with any child. A child must not:

- refuse input that the parent accepts
- return something the parent never would
- raise errors that callers do not expect

BadElectricCar breaks this. The fix is a parent that promises only what every
car can do, and a smaller class for the cars that take fuel.
"""


class Refuelable:
    def refuel(self) -> str:
        return "Refuelled"


class BadElectricCar(Refuelable):
    def refuel(self) -> str:
        raise RuntimeError("electric cars have no fuel tank")  # breaks the promise


class Drivable:
    """Promises only driving."""

    def drive(self) -> str:
        return "Driving"


class FuelCar(Drivable):
    """Adds refuelling, for the cars that can."""

    def refuel(self) -> str:
        return "Refuelled"


class BatteryCar(Drivable):
    pass


def drive_all(cars: list[Drivable]) -> list[str]:
    return [car.drive() for car in cars]  # safe for every child


def demo_liskov() -> None:
    try:
        BadElectricCar().refuel()
    except RuntimeError as error:
        print(f"RuntimeError: {error}")
    print(drive_all([FuelCar(), BatteryCar()]))


# =============================================================================
# 6. FRAGILE BASE CLASS
# =============================================================================
"""
A child depends on how its parent works inside. Here add_all() calls add(),
and the child counts in both, so every car is counted twice.

Nothing is wrong in either class alone. With composition, the counting class
would hold a Garage and use only its public methods.
"""


class Garage:
    def __init__(self) -> None:
        self.cars: list[str] = []

    def add(self, car: str) -> None:
        self.cars.append(car)

    def add_all(self, cars: list[str]) -> None:
        for car in cars:
            self.add(car)  # an inside detail the child must know about


class CountingGarage(Garage):
    """Broken: counts each car of add_all twice."""

    def __init__(self) -> None:
        super().__init__()
        self.count = 0

    def add(self, car: str) -> None:
        self.count += 1
        super().add(car)

    def add_all(self, cars: list[str]) -> None:
        self.count += len(cars)
        super().add_all(cars)


class SafeCounter:
    """Composition: does not depend on how Garage works inside."""

    def __init__(self, garage: Garage) -> None:
        self._garage = garage
        self.count = 0

    def add_all(self, cars: list[str]) -> None:
        self.count += len(cars)
        self._garage.add_all(cars)


def demo_fragile_base() -> None:
    broken, safe = CountingGarage(), SafeCounter(Garage())
    broken.add_all(["Corolla", "Defender"])
    safe.add_all(["Corolla", "Defender"])
    print(broken.count, safe.count)  # 4 2


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Call super().__init__() when the child has its own __init__.
2. super() follows the MRO, which may lead to a sibling.
3. A mixin adds one small ability.
4. __init_subclass__ lets a parent register its children.
5. A child must keep every promise its parent makes.
6. Inheritance ties a child to its parent's inside. Prefer composition
   when you only want to reuse code.

SYNTAX TO REMEMBER
    FullStep.__mro__
    class RatedCar(Mixin, Parent): ...
    class Hatchback(BodyType, kind="hatchback"): ...
"""


if __name__ == "__main__":
    demos = [
        ("1. Extending a parent", demo_extending),
        ("2. MRO and the diamond", demo_mro),
        ("3. Mixins", demo_mixins),
        ("4. __init_subclass__", demo_init_subclass),
        ("5. Liskov substitution", demo_liskov),
        ("6. Fragile base class", demo_fragile_base),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
