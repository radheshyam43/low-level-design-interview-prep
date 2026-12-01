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


class DeliveryPartner:
    def __init__(self, name: str) -> None:
        self.name = name

    def pay(self, trips: int) -> int:
        return trips * 40


class BikeRider(DeliveryPartner):
    def __init__(self, name: str, licence: str) -> None:
        super().__init__(name)  # without this, self.name would not exist
        self.licence = licence

    def pay(self, trips: int) -> int:
        return super().pay(trips) + trips * 10  # fuel money


class NightBikeRider(BikeRider):
    def pay(self, trips: int) -> int:
        return super().pay(trips) * 2


def demo_extending() -> None:
    rider = NightBikeRider("Asha", "MH12")
    print(rider.name, rider.pay(10))  # (400 + 100) * 2
    print(isinstance(rider, DeliveryPartner), issubclass(NightBikeRider, BikeRider))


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


class RatedPartner(JsonMixin, RatingMixin, DeliveryPartner):
    pass


def demo_mixins() -> None:
    partner = RatedPartner("Ravi")
    partner.rate(5)
    print(partner.to_dict())


# =============================================================================
# 4. __init_subclass__: A REGISTRY OF CHILDREN
# =============================================================================
"""
Python calls __init_subclass__ on the parent each time a child class is
defined. Here every vehicle registers itself, so create() needs no if chain.

The child's module must be imported, or Python never runs its definition.

A metaclass can do this too. A metaclass is the class of a class: an object
is made by its class, and a class is made by its metaclass, normally type.
Prefer __init_subclass__. Metaclasses are harder to read, and two parents with
unrelated metaclasses cannot be combined.
"""


class Vehicle:
    _kinds: dict[str, type["Vehicle"]] = {}

    def __init_subclass__(cls, *, kind: str, **kwargs: object) -> None:
        super().__init_subclass__(**kwargs)
        if kind in Vehicle._kinds:
            raise ValueError(f"{kind} is already registered")
        Vehicle._kinds[kind] = cls

    @classmethod
    def create(cls, kind: str) -> "Vehicle":
        try:
            return cls._kinds[kind]()
        except KeyError:
            raise ValueError(f"Unknown vehicle: {kind}") from None


class Cycle(Vehicle, kind="cycle"):
    pass


class Bike(Vehicle, kind="bike"):
    pass


class RegistryMeta(type):
    """The same idea with a metaclass: runs when a class is created."""

    names: list[str] = []

    def __init__(cls, name: str, bases: tuple[type, ...], namespace: dict[str, object]) -> None:
        super().__init__(name, bases, namespace)
        if bases:  # skip the first parent itself
            RegistryMeta.names.append(name)


class Payment(metaclass=RegistryMeta):
    pass


class UpiPayment(Payment):
    pass


def demo_init_subclass() -> None:
    print(type(Payment).__name__, RegistryMeta.names)
    print(type(Vehicle.create("cycle")).__name__)
    try:
        Vehicle.create("rocket")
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

BadDrone breaks this. The fix is a parent that promises only what every
partner can do, and a smaller class for those who can call.
"""


class Contactable:
    def call(self) -> str:
        return "Calling..."


class BadDrone(Contactable):
    def call(self) -> str:
        raise RuntimeError("drones have no phone")  # breaks the promise


class Deliverer:
    """Promises only delivery."""

    def deliver(self) -> str:
        return "Delivered"


class Human(Deliverer):
    """Adds calling, for those who can."""

    def call(self) -> str:
        return "Calling..."


class Drone(Deliverer):
    pass


def deliver_all(partners: list[Deliverer]) -> list[str]:
    return [partner.deliver() for partner in partners]  # safe for every child


def demo_liskov() -> None:
    try:
        BadDrone().call()
    except RuntimeError as error:
        print(f"RuntimeError: {error}")
    print(deliver_all([Human(), Drone()]))


# =============================================================================
# 6. FRAGILE BASE CLASS
# =============================================================================
"""
A child depends on how its parent works inside. Here add_all() calls add(),
and the child counts in both, so every item is counted twice.

Nothing is wrong in either class alone. With composition, the counting class
would hold a Basket and use only its public methods.
"""


class Basket:
    def __init__(self) -> None:
        self.items: list[str] = []

    def add(self, item: str) -> None:
        self.items.append(item)

    def add_all(self, items: list[str]) -> None:
        for item in items:
            self.add(item)  # an inside detail the child must know about


class CountingBasket(Basket):
    """Broken: counts each item of add_all twice."""

    def __init__(self) -> None:
        super().__init__()
        self.count = 0

    def add(self, item: str) -> None:
        self.count += 1
        super().add(item)

    def add_all(self, items: list[str]) -> None:
        self.count += len(items)
        super().add_all(items)


class SafeCounter:
    """Composition: does not depend on how Basket works inside."""

    def __init__(self, basket: Basket) -> None:
        self._basket = basket
        self.count = 0

    def add_all(self, items: list[str]) -> None:
        self.count += len(items)
        self._basket.add_all(items)


def demo_fragile_base() -> None:
    broken, safe = CountingBasket(), SafeCounter(Basket())
    broken.add_all(["Dosa", "Idli"])
    safe.add_all(["Dosa", "Idli"])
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
    class RatedPartner(Mixin, Parent): ...
    class Cycle(Vehicle, kind="cycle"): ...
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
