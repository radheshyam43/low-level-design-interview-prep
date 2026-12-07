# Inheritance

**Video:** [Inheritance in Python](https://youtu.be/1GWh55IP0wU) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** the rental company has petrol cars and electric cars. Both have a brand and a model, and both describe themselves the same way. Only their range differs: one comes from a tank, the other from a battery.

```mermaid
classDiagram
    class Car {
        <<abstract>>
        +brand
        +model
        +describe()
        +range_km(percent_full)*
    }
    class PetrolCar {
        +range_km(percent_full)
    }
    Car <|-- PetrolCar
    Car <|-- ElectricCar
    class ElectricCar {
        +describe()
        +range_km(percent_full)
    }
```

## The problem

In [before_inheritance.py](code/before_inheritance.py), `__init__` and `describe` are copied into both classes. Someone changed one copy, so the two cars now show different messages.

## The idea and code

```python
class ElectricCar(Car):
    def describe(self) -> str:
        return super().describe() + " (electric)"

    def range_km(self, percent_full: int) -> int:
        return percent_full * 4
```

- The common code moves to the parent, `Car`: the brand, the model and `describe`.
- `Car` holds only what every car shares. The range is different for each kind, so `range_km` is abstract, as in [Abstraction](../03-abstraction/README.md): `Car` cannot be created on its own, and a new `DieselCar` cannot silently get the petrol range.
- `PetrolCar` reuses `__init__` and `describe`, and writes its own `range_km`.
- `ElectricCar` **overrides** two methods. In `describe`, `super()` calls the parent's version first and adds to it. In `range_km`, it writes its own version. The input means the same for every car (how full, in percent; the code assumes 0 to 100), so callers never need to know the car type.

**Use it only for "is a".** An electric car *is a* car. A car *has an* engine, so that is composition.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_inheritance.py
python -m pytest tests
```

Full code: [after_inheritance.py](code/after_inheritance.py) · Practice: [interview practice](interview.md) · [OOP questions and answers](../qa.md)

## When not to use it

Do not inherit only to reuse code. If "is a" sounds wrong, use composition.

## Common mistakes

- Making a child class per brand, such as `Toyota(Car)` and `LandRover(Car)`, when only the data differs. Brand is an attribute. Add a child class only when the behaviour differs.
- Putting one kind's behaviour in the parent as a default, such as the petrol range in `Car`. Every new kind then gets it silently, even when it is wrong.
- Saying a car *is an* engine.
- Overriding `__init__` without calling `super().__init__()`.
- Building deep family trees that are hard to follow.

## Summary

1. Common code goes in the parent.
2. Children reuse it, and override only what differs. Behaviour that differs for every kind is abstract in the parent.
3. Use it only for "is a".

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[inheritance_advanced.py](code/inheritance_advanced.py) covers:

1. extending a parent with `super()`
2. MRO and the diamond problem
3. mixins
4. `__init_subclass__` and metaclasses
5. Liskov substitution
6. the fragile base class

## References

- [Python tutorial: inheritance](https://docs.python.org/3/tutorial/classes.html#inheritance)
- [`super`](https://docs.python.org/3/library/functions.html#super)

---

[← Abstraction](../03-abstraction/README.md) · [All OOP topics](../README.md) · [Polymorphism →](../05-polymorphism/README.md)
