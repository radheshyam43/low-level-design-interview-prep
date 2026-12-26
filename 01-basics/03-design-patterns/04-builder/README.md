# Builder

**Video:** [Builder in Python](https://youtu.be/9sP10nmstUw) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** a customer calls: "a Corolla for 3 days, with GPS". The desk fills in a form with five yes/no boxes that have no labels. One tick lands in the wrong box, and the customer gets a child seat.

```mermaid
classDiagram
    class Booking {
        +car
        +days
        +gps
        +child_seat
        +driver
    }
    class BookingBuilder {
        +for_days(days)
        +with_gps()
        +with_child_seat()
        +with_driver()
        +build() Booking
    }
    BookingBuilder ..> Booking : creates
```

## The problem

In [before_builder.py](code/before_builder.py), `Booking("Corolla", 3, True, False, False)` gives no hint about what each `True` means. The caller wanted GPS and got a child seat. A booking for 0 days is also accepted.

## The idea and code

**Build a complex object step by step, with named steps, and check it at the end.**

```python
booking = (
    BookingBuilder("Corolla")
    .for_days(3)
    .with_gps()
    .build()
)
```

- **Each step has a name**, so the call reads like the customer's request.
- **Each step returns `self`**, which allows the steps to be joined in a chain.
- **`build()`** checks the rules in one place, and then creates the booking.
- **`Booking`** is frozen, so it cannot change after it was checked.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_builder.py
python -m pytest tests
```

Full code: [after_builder.py](code/after_builder.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

Python has keyword arguments: `Booking("Corolla", days=3, gps=True)` is clear without a builder. Use a builder when the object is made in several steps, or by different parts of the code.

## Common mistakes

- Writing a builder for a class with three fields.
- Forgetting `return self`, so the next step fails on `None`.
- Creating the object first and checking it later.

## Summary

1. Named steps, and then `build()`.
2. Check all the rules in `build()`.
3. In Python, try keyword arguments first.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[builder_advanced.py](code/builder_advanced.py) covers:

1. **Keyword arguments first** (often the only builder you need)
2. **When a builder wins** (parts are collected over time)
3. **Ready-made recipes** (functions for common combinations)
4. **A builder that never changes** (safe to share and reuse)

## References

- [Builder in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/builder/python/example)
- [`dataclasses`: keyword-only fields](https://docs.python.org/3/library/dataclasses.html#dataclasses.dataclass)

---

[← Abstract Factory](../03-abstract-factory/README.md) · [All design patterns](../README.md) · [Prototype →](../05-prototype/README.md)
