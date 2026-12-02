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
Order("Asha") happens in two steps:

    __new__    creates the empty object and returns it
    __init__   receives that object as self and sets its data

You rarely need __new__. It is used when creation itself must change, for
example to reuse an object that already exists.
"""


class City:
    """Reuses one object per city name."""

    _cities: dict[str, "City"] = {}

    def __new__(cls, name: str) -> "City":
        if name not in cls._cities:
            cls._cities[name] = super().__new__(cls)
        return cls._cities[name]

    def __init__(self, name: str) -> None:
        self.name = name  # runs every time, even for a reused object


def demo_object_creation() -> None:
    print(City("Pune") is City("Pune"))  # True: the same object
    print(City("Pune") is City("Delhi"))  # False


# =============================================================================
# 2. CLASS ATTRIBUTES
# =============================================================================
"""
An attribute written directly under the class is shared by all its objects.

    Good use:  a value that is the same for everyone (a tax rate)
    Trap:      a list or dict, because all objects change the same one

Reading looks at the object first, then the class. Assigning through an object
creates a new attribute on that object only.
"""


class SharedCart:
    """Wrong: every cart uses one list."""

    items: list[str] = []


class Cart:
    """Right: shared tax, separate items."""

    tax_percent = 5

    def __init__(self) -> None:
        self.items: list[str] = []


def demo_class_attributes() -> None:
    first, second = SharedCart(), SharedCart()
    first.items.append("Dosa")
    print(second.items)  # ['Dosa']: the trap
    SharedCart.items.clear()

    asha, ravi = Cart(), Cart()
    asha.tax_percent = 0  # only on this object
    print(asha.tax_percent, ravi.tax_percent)  # 0 5


# =============================================================================
# 3. INSTANCE, CLASS AND STATIC METHODS
# =============================================================================
"""
    instance method   receives the object (self)    most methods
    class method      receives the class (cls)      other ways to create objects
    static method     receives neither              a helper that belongs here

A class method uses cls, so it also works for child classes.
"""


class Order:
    def __init__(self, customer: str, total: int) -> None:
        self.customer = customer
        self.total = total

    def is_large(self) -> bool:
        return self.total >= 1000

    @classmethod
    def from_text(cls, text: str) -> "Order":
        """Create an order from text such as 'Asha:110'."""
        customer, total = text.split(":")
        return cls(customer, int(total))  # cls, not Order, so children work too

    @staticmethod
    def is_valid_total(total: int) -> bool:
        return total > 0


class GiftOrder(Order):
    pass


def demo_kinds_of_methods() -> None:
    print(Order.from_text("Asha:110").total)
    print(type(GiftOrder.from_text("Ravi:1500")).__name__)  # GiftOrder
    print(Order.is_valid_total(0))


# =============================================================================
# 4. EQUALITY AND HASH: VALUE OBJECTS AND ENTITIES
# =============================================================================
"""
    is    same object?
    ==    equal? By default this is the same as is. __eq__ changes it.

    Value object   equal when its values are equal     money, address, dish
    Entity         equal when its ID is equal          order, customer

Sets and dictionary keys need a hash. Two rules:
- Equal objects must have the same hash.
- The hash must not change, so build it from data that does not change.
  Here _name, _price and _id are internal by convention only: changing one
  after the object is in a set or dict breaks lookups. Topic 7 shows frozen
  dataclasses, which really block changes.

If you define __eq__ alone, Python sets __hash__ to None.
"""


class Dish:
    """Value object: compared by value."""

    def __init__(self, name: str, price: int) -> None:
        self._name = name
        self._price = price

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Dish):
            return NotImplemented  # lets Python try the other object's __eq__
        return (self._name, self._price) == (other._name, other._price)

    def __hash__(self) -> int:
        return hash((self._name, self._price))


class Customer:
    """Entity: the same customer even after a name change."""

    def __init__(self, customer_id: int, name: str) -> None:
        self._id = customer_id
        self.name = name

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Customer):
            return NotImplemented
        return self._id == other._id

    def __hash__(self) -> int:
        return hash(self._id)  # never the name, because it can change


def demo_equality() -> None:
    print(Dish("Dosa", 80) == Dish("Dosa", 80))  # True
    print(len({Dish("Dosa", 80), Dish("Dosa", 80)}))  # 1
    print(Customer(1, "Asha") == Customer(1, "Asha Rao"))  # True
    print(Dish("Dosa", 80) == "Dosa")  # False, not an error


# =============================================================================
# 5. TEXT FORM: __repr__ AND __str__
# =============================================================================
"""
    __repr__   for developers: exact, shown in logs and inside lists
    __str__    for users: friendly, used by print

Without __str__, print uses __repr__. If you write only one, write __repr__.
"""


class Receipt:
    def __init__(self, customer: str, total: int) -> None:
        self.customer = customer
        self.total = total

    def __repr__(self) -> str:
        return f"Receipt(customer={self.customer!r}, total={self.total})"

    def __str__(self) -> str:
        return f"{self.customer} paid Rs {self.total}"


def demo_text_form() -> None:
    receipt = Receipt("Asha", 110)
    print(receipt)  # __str__
    print([receipt])  # a list uses __repr__ for its items


# =============================================================================
# 6. __slots__
# =============================================================================
"""
Normally each object keeps its attributes in its own dictionary (__dict__).
__slots__ replaces it with a fixed set of attributes:

    Gain:   less memory, useful with very many objects
    Cost:   no new attributes, and limits with multiple inheritance
"""


class Location:
    __slots__ = ("lat", "lng")

    def __init__(self, lat: float, lng: float) -> None:
        self.lat = lat
        self.lng = lng


def demo_slots() -> None:
    place = Location(18.5, 73.8)
    print(hasattr(place, "__dict__"))  # False
    try:
        place.city = "Pune"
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


class GodOrder:
    """Wrong: prices, payment and messages in one class."""

    def __init__(self, total: int, phone: str) -> None:
        self.total = total
        self.phone = phone
        self.paid = False

    def pay(self) -> None:
        self.paid = True

    def final_price(self) -> int:
        return self.total + 40  # uses only total

    def sms(self) -> str:
        return f"To {self.phone}: order placed"  # uses only phone


class Bill:
    """One job: the price."""

    def __init__(self, total: int) -> None:
        self._total = total

    def final_price(self) -> int:
        return self._total + 40


class SmsSender:
    """One job: messages."""

    def send(self, phone: str, text: str) -> str:
        return f"To {phone}: {text}"


class Checkout:
    """One job: run the steps in order. The rules stay in the other classes."""

    def __init__(self, sender: SmsSender) -> None:
        self._sender = sender

    def place(self, bill: Bill, phone: str) -> str:
        return self._sender.send(phone, f"order placed for Rs {bill.final_price()}")


def demo_cohesion() -> None:
    print(GodOrder(110, "9000000001").sms())
    print(Checkout(SmsSender()).place(Bill(110), "9000000001"))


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
        if not isinstance(other, Dish): return NotImplemented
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
