# Liskov Substitution

**Video:** [Liskov Substitution in Python](https://youtu.be/S9PiiECaCBo) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** every evening, Ravi gets the fleet ready by refuelling each car. One day the company buys an electric car. The code reaches it, crashes, and the Defender behind it never gets fuel. The electric car is a car, but it cannot do what the code expects from every car.

```mermaid
classDiagram
    class Car {
        <<abstract>>
        +model
        +get_ready()*
    }
    class FuelCar {
        +refuel()
        +get_ready()
    }
    class ElectricCar {
        +charge()
        +get_ready()
    }
    Car <|-- FuelCar
    Car <|-- ElectricCar
```

## The problem

In [before_liskov_substitution.py](code/before_liskov_substitution.py), the parent promises `refuel()`, and `ElectricCar` raises an error instead. Code that was correct for `Car` now fails, and the cars after it in the list are skipped.

## The idea and code

**Code that works with the parent must also work with every child.** So the parent must promise only what every child can do.

```python
class Car(ABC):
    @abstractmethod
    def get_ready(self) -> str: ...


class ElectricCar(Car):
    def charge(self) -> str:
        return f"{self.model}: battery is full"

    def get_ready(self) -> str:
        return self.charge()
```

- **`get_ready()`** is a promise that every car can keep.
- **`refuel()`** moves down to `FuelCar`, the only kind that has a tank.
- **`get_all_ready()`** works with any car, including kinds added later.

The same idea in other words: a child must not ask for more, give back less, or raise errors the caller does not expect. It is named after Barbara Liskov, who described it.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_liskov_substitution.py
python -m pytest tests
```

Full code: [after_liskov_substitution.py](code/after_liskov_substitution.py) · Practice: [interview practice](interview.md) · [SOLID questions and answers](../qa.md)

## When not to use it

This one is not optional when you use inheritance: a child that breaks the parent's promise is a bug. If a child cannot keep the promise, do not inherit. Use composition instead.

## Common mistakes

- Raising `NotImplementedError` in a child because the method makes no sense there.
- Adding `isinstance(car, ElectricCar)` checks around the problem, in every caller.
- Trusting "is a" from real life. Compare what the two classes promise.

## Summary

1. A child must work wherever its parent works.
2. Promise only what every child can do.
3. If a child cannot keep the promise, change the parent or do not inherit.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[liskov_substitution_advanced.py](code/liskov_substitution_advanced.py) covers:

1. the input rule: a child must not ask for more
2. the output rule: a child must not give back less
3. the history rule: an odometer that can be reset
4. square and rectangle
5. one check that runs on every child

## References

- [Liskov substitution principle](https://en.wikipedia.org/wiki/Liskov_substitution_principle)
- [mypy: incompatible overrides](https://mypy.readthedocs.io/en/stable/common_issues.html#incompatible-overrides)

---

[← Open/closed](../02-open-closed/README.md) · [All SOLID topics](../README.md) · [Interface segregation →](../04-interface-segregation/README.md)
