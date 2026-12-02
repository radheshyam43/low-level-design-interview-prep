# Class and Object

**Video:** coming soon

**Story:** every customer fills in the same order form, but each filled form is different. The blank form is the **class**. Each filled form is an **object**.

```mermaid
classDiagram
    class Order {
        +customer
        +items
        +add_item(name, price)
        +total()
    }
```

In diagrams, `+` means public and `-` means internal.

## The problem

With a dictionary and loose functions, nothing ties the data to its behaviour, and nothing makes sure every order has the same parts. In [before_class_and_object.py](code/before_class_and_object.py), one order is created without its `items` list. Nothing complains until `total()` runs, far from the real mistake.

A class fixes this: `__init__` gives every order a customer and an `items` list.

## The idea and code

```python
class Order:
    def __init__(self, customer: str) -> None:
        self.customer = customer
        self.items: list[tuple[str, int]] = []
```

- `__init__` runs when an object is created and sets its starting data.
- `self` is the object the method was called on.
- `customer: str` is a type hint. It helps readers and tools; Python does not check it when the code runs.
- `asha = Order("Asha")` creates one object. Each object has its own `items`.

A class does not catch every typo: Python still allows `asha.item = []`.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_class_and_object.py
python -m pytest tests
```

Full code: [after_class_and_object.py](code/after_class_and_object.py) · Practice: [interview practice](interview.md) · [OOP questions and answers](../qa.md)

## When not to use it

A single calculation with no data to keep is simpler as a plain function.

## Common mistakes

- Writing `items = []` under the class, so all objects share one list.
- Forgetting `self`, as in `items.append(...)` instead of `self.items.append(...)`.
- Putting everything in one huge class.

## Summary

1. A class is the design; an object is one instance of it.
2. Each object has its own data.
3. Methods keep behaviour next to the data.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[class_and_object_advanced.py](code/class_and_object_advanced.py) covers:

1. object creation with `__new__`
2. class attributes and the shared-list trap
3. class and static methods
4. equality, hash, value objects and entities
5. `__repr__` and `__str__`
6. `__slots__`
7. cohesion and god classes

## References

- [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html)

---

[All OOP topics](../README.md) · [Encapsulation →](../02-encapsulation/README.md)
