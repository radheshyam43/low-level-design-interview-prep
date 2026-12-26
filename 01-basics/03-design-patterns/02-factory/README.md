# Factory

**Video:** [Factory in Python](https://youtu.be/ktWWq1GElN0) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** a customer asks for "an electric car". The front desk, the website and the pricing team each keep their own list of what that means. Asha adds electric cars and updates one list. The website still says it does not know them.

```mermaid
classDiagram
    class Car {
        <<abstract>>
        +rent(days)*
    }
    class create_car {
        <<function>>
        kind to Car
    }
    Car <|-- Hatchback
    Car <|-- Suv
    Car <|-- ElectricCar
    create_car ..> Car : creates
    quote ..> create_car
    book ..> create_car
```

## The problem

In [before_factory.py](code/before_factory.py), `quote()` and `book()` each have their own `if` chain to create a car. The electric car was added to only one of them, so a customer can book it but cannot get a price.

## The idea and code

**Put the choice of which class to create in one place.** Everyone else asks that place.

```python
CARS: dict[str, type[Car]] = {
    "hatchback": Hatchback,
    "suv": Suv,
    "electric": ElectricCar,
}


def create_car(kind: str) -> Car:
    if kind not in CARS:
        raise ValueError(f"Unknown car: {kind}")
    return CARS[kind]()
```

- **`CARS`** maps each name to its class. A new kind is one new line.
- **`create_car()`** is the factory. In Python, a function is enough.
- **`quote()` and `book()`** know only `Car`. They never name a child class.
- An unknown kind raises a clear error.

This is called a **simple factory**. In the **Factory Method** pattern, a method does the creating and child classes override it. The advanced file shows it.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_factory.py
python -m pytest tests
```

Full code: [after_factory.py](code/after_factory.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

If you already know which class you need, call it directly. `ElectricCar()` is clearer than `create_car("electric")`.

## Common mistakes

- Returning `None` for an unknown kind, so that the error appears somewhere else.
- Putting prices and rules in the factory. Its only job is to create.
- Calling the child classes directly in some places, so the choice is spread out again.

## Summary

1. One place decides which class to create.
2. The rest of the code uses only the parent type.
3. In Python, start with a function and a dict.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[factory_advanced.py](code/factory_advanced.py) covers:

1. **Factory Method** (the parent runs the steps, and a child creates the object)
2. **Named constructors** (a classmethod that builds from another format)
3. **Factories with settings** (a function that returns a ready-made factory)
4. **Cars that register themselves** (no shared list to edit)

## References

- [Factory Method in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/factory-method/python/example)
- [`classmethod`](https://docs.python.org/3/library/functions.html#classmethod)

---

[← Singleton](../01-singleton/README.md) · [All design patterns](../README.md) · [Abstract Factory →](../03-abstract-factory/README.md)
