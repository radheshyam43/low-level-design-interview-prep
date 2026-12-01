# Class and Object

**Video:** coming soon

**Story:** every customer fills in the same order form, but each filled form is different. The blank form is the **class**. Each filled form is an **object**.

```mermaid
classDiagram
    class Order {
        customer
        items
        add_item(name, price)
        total()
    }
```

## The problem

With a dictionary and loose functions, nothing ties the data to its behaviour. A mistyped key creates a new key without any error: see [class_and_object_before.py](code/class_and_object_before.py).

## The idea and code

```python
class Order:
    def __init__(self, customer):
        self.customer = customer
        self.items = []
```

- `__init__` runs when an object is created and sets its starting data.
- `self` is the object the method was called on.
- `asha = Order("Asha")` creates one object. Each object has its own `items`.

A class does not catch every typo: Python still allows `asha.item = []`.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/class_and_object.py
python -m pytest
```

Full code: [class_and_object.py](code/class_and_object.py) · Practice: [interview questions](interview-questions.md)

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

## References

- [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html)

---

[All OOP topics](../README.md) · [Encapsulation →](../02-encapsulation/README.md)
