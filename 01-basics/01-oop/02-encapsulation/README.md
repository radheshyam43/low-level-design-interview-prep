# Encapsulation

**Video:** [Encapsulation in Python](https://youtu.be/nwxQtgUPL_Q) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** a car has two meters. The trip meter can be reset by the driver at any time. The odometer must never go back, because rolling it back before selling a car is fraud. You cannot open the dashboard and type in a new number: the only way to change the odometer is to drive.

```mermaid
classDiagram
    class Car {
        +model
        -_km
        -_trip_km
        +km
        +trip_km
        +drive(km)
        +reset_trip()
    }
```

## The problem

In [before_encapsulation.py](code/before_encapsulation.py), any code can write `car.km = 5_000` and roll back 45,000 km.

## The idea and code

Keep the data inside, and allow changes only through methods that check the rules.

```python
@property
def km(self) -> int:
    return self._km

def drive(self, km: int) -> None:
    if km <= 0:
        raise ValueError("km must be positive")
    self._km += km
    self._trip_km += km
```

- `_km` tells other programmers "internal, do not touch". Python does not enforce it.
- `@property` without a setter makes `km` read-only from outside.
- `drive` and `reset_trip` are the only intended ways to change the meters, so the rules live in one class: the odometer only goes up, the trip meter may restart.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_encapsulation.py
python -m pytest tests
```

Full code: [after_encapsulation.py](code/after_encapsulation.py) · Practice: [interview practice](interview.md) · [OOP questions and answers](../qa.md)

## When not to use it

A simple record with no rules does not need properties. A `dataclass` is enough.

## Common mistakes

- Adding a setter with no checks for every field.
- Thinking `_km` is locked. It is only a convention.
- Returning an internal list that callers can then change.

## Summary

1. Keep data and its rules together.
2. Change state through methods that check the rules.
3. Expose only what callers need.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[encapsulation_advanced.py](code/encapsulation_advanced.py) covers:

1. access levels and name mangling (`__code`)
2. properties for checked and calculated values
3. descriptors, to reuse one rule on many fields, and how `@property` works inside
4. read-only views of internal data
5. a thread-safe fuel card with a daily limit
6. a transfer between two fuel cards without deadlock

## References

- [`property`](https://docs.python.org/3/library/functions.html#property)
- [Private variables](https://docs.python.org/3/tutorial/classes.html#private-variables)

---

[← Class and object](../01-class-and-object/README.md) · [All OOP topics](../README.md) · [Abstraction →](../03-abstraction/README.md)
