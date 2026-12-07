# Python for LLD

**Video:** [Python for LLD](https://youtu.be/U8qOc5vPYs8) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** a mechanic works faster with the right tools. Python has three that keep designs short and safe: `dataclass`, `Enum` and `Protocol`.

```mermaid
classDiagram
    class RentalCar {
        +model
        +plate
        +trips
        +status
        +move_to(status, notifier)
    }
    class CarStatus {
        <<enumeration>>
        AVAILABLE
        RENTED
        IN_SERVICE
    }
    class Notifier {
        <<protocol>>
        +send(message)
    }
    RentalCar o-- Plate
    RentalCar --> CarStatus
    RentalCar ..> Notifier
    Notifier <|.. PrintNotifier
```

## The problem

In [before_python_for_lld.py](code/before_python_for_lld.py), two equal number plates do not compare as equal, and the status `"rentd"` is accepted without any error.

## The idea and code

```python
class CarStatus(Enum):
    AVAILABLE = "available"
    RENTED = "rented"


@dataclass(frozen=True)
class Plate:
    number: str


class Notifier(Protocol):
    def send(self, message: str) -> None: ...
```

- **`Enum`** gives a fixed set of names. A typo such as `CarStatus.RENTD` fails at once.
- **`@dataclass`** writes `__init__`, `__repr__` and `__eq__` for you. `frozen=True` stops fields being reassigned.
- **`field(default_factory=list)`** gives each car its own `trips` list.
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
- Writing `trips: list = []` in a dataclass, which raises `ValueError`.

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
