# Interface Segregation

**Video:** [Interface Segregation in Python](https://youtu.be/cOM208emGGc) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** Asha writes one job description for all her staff: rent out cars, and repair them. The person at the front desk has to sign it too, although they have never repaired a car. One day a broken Corolla is sent to them, because the paper says they can do it.

```mermaid
classDiagram
    class RentsOut {
        <<protocol>>
        +rent_out(car)
    }
    class Repairs {
        <<protocol>>
        +repair(car)
    }
    RentsOut <|.. FrontDesk
    Repairs <|.. Mechanic
    RentsOut <|.. BranchOwner
    Repairs <|.. BranchOwner
```

## The problem

In [before_interface_segregation.py](code/before_interface_segregation.py), `Staff` is one big interface. `FrontDesk` is forced to write a `repair()` method that only raises an error, and nothing warns the caller until the code runs.

## The idea and code

**Do not make a class or a caller depend on methods it does not use.** Split the big interface into small ones, one per role.

```python
class RentsOut(Protocol):
    def rent_out(self, car: str) -> str: ...


class Repairs(Protocol):
    def repair(self, car: str) -> str: ...


def send_to_workshop(staff: Repairs, car: str) -> str:
    return staff.repair(car)
```

- **`FrontDesk`** and **`Mechanic`** write only what they can do.
- **`BranchOwner`** does both jobs, so it fits both interfaces.
- **`send_to_workshop()`** asks only for `repair()`. A type checker such as mypy now rejects `send_to_workshop(FrontDesk(), ...)` before the code runs.

**How is this different from Liskov?** Liskov is about a child that breaks a promise. Interface segregation is about a promise that was too big. A fat interface often leads to a broken promise, as it does here.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_interface_segregation.py
python -m pytest tests
```

Full code: [after_interface_segregation.py](code/after_interface_segregation.py) · Practice: [interview practice](interview.md) · [SOLID questions and answers](../qa.md)

## When not to use it

If every class has all the methods, and every caller uses them together, one interface is clearer. Split when a class or a caller needs only a part.

## Common mistakes

- Filling a method you do not need with `pass` or `NotImplementedError`.
- Splitting to one method per interface, even when the methods are always used together.
- Listing everything a class can do, instead of what the caller needs.

## Summary

1. Many small interfaces are better than one big one.
2. Write each one for the code that calls it.
3. One class can fit several interfaces.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[interface_segregation_advanced.py](code/interface_segregation_advanced.py) covers:

1. the caller decides what is in the interface
2. a read side and a write side
3. joining small interfaces
4. a small interface in front of a big library class
5. how small is right

## References

- [`typing.Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol)
- [Interface segregation principle](https://en.wikipedia.org/wiki/Interface_segregation_principle)

---

[← Liskov substitution](../03-liskov-substitution/README.md) · [All SOLID topics](../README.md) · [Dependency inversion →](../05-dependency-inversion/README.md)
