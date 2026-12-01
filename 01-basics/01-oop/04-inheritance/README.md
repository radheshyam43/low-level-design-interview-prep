# Inheritance

**Video:** coming soon

**Story:** bike and cycle riders both log in to the delivery app in the same way. Only their delivery time differs.

```mermaid
classDiagram
    class DeliveryPartner {
        name
        login()
        delivery_time(km)
    }
    DeliveryPartner <|-- BikeRider
    DeliveryPartner <|-- CycleRider
    class CycleRider {
        delivery_time(km)
    }
```

## The problem

In [inheritance_before.py](code/inheritance_before.py), `login` is copied into both classes. A change to login means a change in every rider class.

## The idea and code

```python
class CycleRider(DeliveryPartner):
    def delivery_time(self, km):
        return super().delivery_time(km) * 2
```

- The common code moves to the parent, `DeliveryPartner`.
- `BikeRider` changes nothing and inherits everything.
- `CycleRider` **overrides** `delivery_time`. `super()` calls the parent's version first.

**Use it only for "is a".** A rider *is a* delivery partner. A rider *has a* bike, so that is composition.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/inheritance.py
python -m pytest
```

Full code: [inheritance.py](code/inheritance.py) · Practice: [interview questions](interview-questions.md)

## When not to use it

Do not inherit only to reuse code. If "is a" sounds wrong, use composition.

## Common mistakes

- Saying a rider *is a* bike.
- Overriding `__init__` without calling `super().__init__()`.
- Building deep family trees that are hard to follow.

## Summary

1. Common code goes in the parent.
2. Children reuse it, and override only what differs.
3. Use it only for "is a".

## References

- [Python tutorial: inheritance](https://docs.python.org/3/tutorial/classes.html#inheritance)
- [`super`](https://docs.python.org/3/library/functions.html#super)

---

[← Abstraction](../03-abstraction/README.md) · [All OOP topics](../README.md)
