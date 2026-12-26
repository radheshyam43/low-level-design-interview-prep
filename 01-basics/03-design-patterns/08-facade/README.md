# Facade

**Video:** [Facade in Python](https://youtu.be/Nu7wkKgq8og) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** when a car comes back, four things must happen: check the fuel, look for damage, make the bill, return the deposit. The front desk does all four. The new mobile app was written in a hurry and forgets the damage check, so a customer with a broken mirror gets the full deposit back.

```mermaid
classDiagram
    class ReturnDesk {
        +return_car(car)
    }
    ReturnDesk --> FuelCheck
    ReturnDesk --> DamageCheck
    ReturnDesk --> Deposit
    front_desk ..> ReturnDesk
    mobile_app ..> ReturnDesk
```

## The problem

In [before_facade.py](code/before_facade.py), every caller must know all the parts and the right order. The mobile app leaves out one step, and the deposit is wrong.

## The idea and code

**Give a group of classes one simple front door.** The callers use one method, and the steps live in one place.

```python
class ReturnDesk:
    def __init__(self) -> None:
        self._fuel = FuelCheck()
        self._damage = DamageCheck()
        self._deposit = Deposit()

    def return_car(self, car: Car) -> int:
        charges = self._fuel.charge(car) + self._damage.charge(car)
        return self._deposit.refund(charges)
```

- **`ReturnDesk`** is the facade. It knows the parts and their order.
- **The parts stay small**, each with one job. They do not know about the facade.
- **The front desk and the app** call `return_car()`, so nobody can forget a step.
- Special cases may still use a part directly. A facade does not lock the door.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_facade.py
python -m pytest tests
```

Full code: [after_facade.py](code/after_facade.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

If there is only one part, or one caller, a facade is an extra layer with no benefit.

## Common mistakes

- Writing the rules inside the facade. It calls the parts, and they do the work.
- Letting it grow until it handles rentals, staff and payments. Make several small ones.
- Returning the inner parts to callers, so they depend on them again.

## Summary

1. One simple method for a job with many steps.
2. The steps and their order live in one place.
3. The parts stay independent.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[facade_advanced.py](code/facade_advanced.py) covers:

1. **Pass the parts in** (a facade that is easy to test)
2. **When a step fails** (undo the steps that already worked)
3. **Not one big class** (several small front doors)

## References

- [Facade in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/facade/python/example)

---

[← Decorator](../07-decorator/README.md) · [All design patterns](../README.md) · [Proxy →](../09-proxy/README.md)
