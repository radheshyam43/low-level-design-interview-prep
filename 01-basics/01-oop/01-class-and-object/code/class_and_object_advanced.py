"""
CLASS AND OBJECT: GO DEEPER
===========================
A class is the design. An object is one instance of it, with its own data.

Read after_class_and_object.py first. This file answers the questions that come next.

Key concepts:
1. Object creation     - __new__ creates, __init__ sets up
2. Class attributes    - shared by all objects, and the trap that follows
3. Kinds of methods    - instance, class and static methods
4. Equality and hash   - value objects and entities
5. Text form           - __repr__ for developers, __str__ for users
6. __slots__           - a fixed set of attributes
7. Cohesion            - keep one clear job per class, avoid god classes

How to run:
    python class_and_object_advanced.py
"""


# =============================================================================
# 1. OBJECT CREATION: __new__ AND __init__
# =============================================================================
"""
Car("Toyota", "Corolla") happens in two steps:

    __new__    creates the empty object and returns it
    __init__   receives that object as self and sets its data

You rarely need __new__. It is used when creation itself must change, for
example to reuse an object that already exists.
"""


class Brand:
    """Reuses one object per brand name."""

    _brands: dict[str, "Brand"] = {}

    def __new__(cls, name: str) -> "Brand":
        if name not in cls._brands:
            cls._brands[name] = super().__new__(cls)
        return cls._brands[name]

    def __init__(self, name: str) -> None:
        self.name = name  # runs every time, even for a reused object


def demo_object_creation() -> None:
    print(Brand("Toyota") is Brand("Toyota"))  # True: the same object
    print(Brand("Toyota") is Brand("Land Rover"))  # False


# =============================================================================
# 2. CLASS ATTRIBUTES
# =============================================================================
"""
An attribute written directly under the class is shared by all its objects.

    Good use:  a value that is the same for every car (number of seats)
    Trap:      a list or dict, because all objects change the same one

Reading looks at the object first, then the class. Assigning through an object
creates a new attribute on that object only.
"""


class SharedTripLog:
    """Wrong: every car uses one list."""

    trips: list[int] = []


class TripLog:
    """Right: shared seat count, separate trips."""

    seats = 5

    def __init__(self) -> None:
        self.trips: list[int] = []


def demo_class_attributes() -> None:
    first, second = SharedTripLog(), SharedTripLog()
    first.trips.append(120)
    print(second.trips)  # [120]: the trap
    SharedTripLog.trips.clear()

    asha, ravi = TripLog(), TripLog()
    ravi.seats = 7  # only on this object
    print(asha.seats, ravi.seats)  # 5 7


# =============================================================================
# 3. INSTANCE, CLASS AND STATIC METHODS
# =============================================================================
"""
    instance method   receives the object (self)    most methods
    class method      receives the class (cls)      other ways to create objects
    static method     receives neither              a helper that belongs here

A class method uses cls, so it also works for child classes.
"""


class UsedCar:
    def __init__(self, model: str, km: int) -> None:
        self.model = model
        self.km = km

    def needs_service(self) -> bool:
        return self.km >= 10_000

    @classmethod
    def from_text(cls, text: str) -> "UsedCar":
        """Create a car from text such as 'Corolla:12000'."""
        model, km = text.split(":")
        return cls(model, int(km))  # cls, not UsedCar, so children work too

    @staticmethod
    def is_valid_km(km: int) -> bool:
        return km >= 0


class UsedElectricCar(UsedCar):
    pass


def demo_kinds_of_methods() -> None:
    print(UsedCar.from_text("Corolla:12000").km)
    print(type(UsedElectricCar.from_text("Nexon:15000")).__name__)  # UsedElectricCar
    print(UsedCar.is_valid_km(-5))


# =============================================================================
# 4. EQUALITY AND HASH: VALUE OBJECTS AND ENTITIES
# =============================================================================
"""
    is    same object?
    ==    equal? By default this is the same as is. __eq__ changes it.

    Value object   equal when its values are equal     colour, car model, money
    Entity         equal when its ID is equal          a real car, a customer

A real car keeps its VIN (the number stamped on it) for life, even when it gets
a new number plate. So a car is an entity, compared by VIN.

Sets and dictionary keys need a hash. Two rules:
- Equal objects must have the same hash.
- The hash must not change, so build it from data that does not change.
  Here _brand, _name and _vin are internal by convention only: changing one
  after the object is in a set or dict breaks lookups. Topic 7 shows frozen
  dataclasses, which really block changes.

If you define __eq__ alone, Python sets __hash__ to None.
"""


class CarModel:
    """Value object: compared by value."""

    def __init__(self, brand: str, name: str) -> None:
        self._brand = brand
        self._name = name

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, CarModel):
            return NotImplemented  # lets Python try the other object's __eq__
        return (self._brand, self._name) == (other._brand, other._name)

    def __hash__(self) -> int:
        return hash((self._brand, self._name))


class RegisteredCar:
    """Entity: the same car even after a new number plate."""

    def __init__(self, vin: str, plate: str) -> None:
        self._vin = vin
        self.plate = plate

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, RegisteredCar):
            return NotImplemented
        return self._vin == other._vin

    def __hash__(self) -> int:
        return hash(self._vin)  # never the plate, because it can change


def demo_equality() -> None:
    print(CarModel("Toyota", "Corolla") == CarModel("Toyota", "Corolla"))  # True
    print(len({CarModel("Toyota", "Corolla"), CarModel("Toyota", "Corolla")}))  # 1
    print(RegisteredCar("VIN1", "KA01") == RegisteredCar("VIN1", "MH02"))  # True
    print(CarModel("Toyota", "Corolla") == "Corolla")  # False, not an error


# =============================================================================
# 5. TEXT FORM: __repr__ AND __str__
# =============================================================================
"""
    __repr__   for developers: exact, shown in logs and inside lists
    __str__    for users: friendly, used by print

Without __str__, print uses __repr__. If you write only one, write __repr__.
"""


class RentalReceipt:
    def __init__(self, customer: str, total: int) -> None:
        self.customer = customer
        self.total = total

    def __repr__(self) -> str:
        return f"RentalReceipt(customer={self.customer!r}, total={self.total})"

    def __str__(self) -> str:
        return f"{self.customer} paid Rs {self.total}"


def demo_text_form() -> None:
    receipt = RentalReceipt("Asha", 4500)
    print(receipt)  # __str__
    print([receipt])  # a list uses __repr__ for its items


# =============================================================================
# 6. __slots__
# =============================================================================
"""
Normally each object keeps its attributes in its own dictionary (__dict__).
__slots__ replaces it with a fixed set of attributes:

    Gain:   less memory, useful with very many objects (GPS points from every car)
    Cost:   no new attributes, and limits with multiple inheritance
"""


class GpsPoint:
    __slots__ = ("lat", "lng")

    def __init__(self, lat: float, lng: float) -> None:
        self.lat = lat
        self.lng = lng


def demo_slots() -> None:
    point = GpsPoint(18.5, 73.8)
    print(hasattr(point, "__dict__"))  # False
    try:
        point.city = "Pune"
    except AttributeError:
        print("AttributeError: cannot add a new attribute")


# =============================================================================
# 7. COHESION AND GOD CLASSES
# =============================================================================
"""
Cohesion = how closely the parts of a class belong together.

A god class does everything. Signs of one:
- you need "and" to describe its job
- some methods use only some of its attributes
- many unrelated changes touch the same class

Split it by job, and let one small class run the steps.
"""


class GodRental:
    """Wrong: prices, payment and messages in one class."""

    def __init__(self, rent: int, phone: str) -> None:
        self.rent = rent
        self.phone = phone
        self.paid = False

    def pay(self) -> None:
        self.paid = True

    def final_price(self) -> int:
        return self.rent + 200  # uses only rent

    def sms(self) -> str:
        return f"To {self.phone}: booking confirmed"  # uses only phone


class RentalBill:
    """One job: the price (rent plus a cleaning fee)."""

    def __init__(self, rent: int) -> None:
        self._rent = rent

    def final_price(self) -> int:
        return self._rent + 200


class SmsSender:
    """One job: messages."""

    def send(self, phone: str, text: str) -> str:
        return f"To {phone}: {text}"


class BookingDesk:
    """One job: run the steps in order. The rules stay in the other classes."""

    def __init__(self, sender: SmsSender) -> None:
        self._sender = sender

    def book(self, bill: RentalBill, phone: str) -> str:
        return self._sender.send(phone, f"booking confirmed for Rs {bill.final_price()}")


def demo_cohesion() -> None:
    print(GodRental(4500, "9000000001").sms())
    print(BookingDesk(SmsSender()).book(RentalBill(4500), "9000000001"))


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. __new__ creates the object; __init__ sets it up.
2. Never share a list or dict as a class attribute by accident.
3. Use a class method for another way to create an object.
4. Value objects compare by value; entities compare by ID.
5. Define __hash__ with __eq__, from data that does not change.
6. Use __slots__ only when you have very many small objects.
7. Give each class one clear job.

SYNTAX TO REMEMBER
    @classmethod
    def from_text(cls, text): return cls(...)

    def __eq__(self, other):
        if not isinstance(other, CarModel): return NotImplemented
"""


if __name__ == "__main__":
    demos = [
        ("1. Object creation", demo_object_creation),
        ("2. Class attributes", demo_class_attributes),
        ("3. Kinds of methods", demo_kinds_of_methods),
        ("4. Equality and hash", demo_equality),
        ("5. Text form", demo_text_form),
        ("6. __slots__", demo_slots),
        ("7. Cohesion", demo_cohesion),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
