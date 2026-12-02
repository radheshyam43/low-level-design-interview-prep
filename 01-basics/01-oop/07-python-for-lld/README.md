# Python for LLD

**Video:** coming soon

**Story:** a kitchen moves faster with the right tools. Python has three that keep designs short and safe: `dataclass`, `Enum` and `Protocol`.

```mermaid
classDiagram
    class Order {
        +customer
        +items
        +status
        +move_to(status, notifier)
    }
    class OrderStatus {
        <<enumeration>>
        PLACED
        PREPARING
        DELIVERED
    }
    class Notifier {
        <<protocol>>
        +send(message)
    }
    Order *-- Item
    Order --> OrderStatus
    Order ..> Notifier
    Notifier <|.. PrintNotifier
```

## The problem

In [before_python_for_lld.py](code/before_python_for_lld.py), two equal items do not compare as equal, and the status `"deliverd"` is accepted without any error.

## The idea and code

```python
class OrderStatus(Enum):
    PLACED = "placed"
    DELIVERED = "delivered"


@dataclass(frozen=True)
class Item:
    name: str
    price: int


class Notifier(Protocol):
    def send(self, message: str) -> None: ...
```

- **`Enum`** gives a fixed set of names. A typo such as `OrderStatus.DELIVERD` fails at once.
- **`@dataclass`** writes `__init__`, `__repr__` and `__eq__` for you. `frozen=True` stops fields being reassigned.
- **`field(default_factory=list)`** gives each object its own list.
- **`Protocol`** describes what an object must be able to do, with no inheritance needed.
- Type hints are not checked when the code runs. A tool such as mypy checks them.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_python_for_lld.py
python -m pytest tests
```

Full code: [after_python_for_lld.py](code/after_python_for_lld.py) · Practice: [interview practice](interview.md) · [OOP questions and answers](../qa.md)

## When not to use it

A class with many rules and little data is clearer as a normal class. A dataclass suits classes that mainly hold data.

## Common mistakes

- Using a plain string for a fixed set of states.
- Thinking `frozen=True` also freezes a list inside the object.
- Writing `items: list = []` in a dataclass, which raises `ValueError`.

## Summary

1. `Enum` for fixed choices.
2. `dataclass` for data; frozen when it should not change.
3. `Protocol` for "anything that can do this".

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[python_for_lld_advanced.py](code/python_for_lld_advanced.py) covers:

1. dataclass options
2. value objects
3. enum with behaviour
4. generics and the repository pattern
5. `Protocol` in a design
6. context managers

## References

- [`dataclasses`](https://docs.python.org/3/library/dataclasses.html)
- [`enum`](https://docs.python.org/3/library/enum.html)
- [`typing.Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol)

---

[← Composition and UML](../06-composition-and-uml/README.md) · [All OOP topics](../README.md)
