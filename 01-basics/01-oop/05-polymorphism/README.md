# Polymorphism

**Video:** [Polymorphism in Python](https://youtu.be/pPV3Z1trOiQ) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** a customer wants the cheapest car for their trip. The app asks every car the same question: "how much for this many days?" Each kind of car works out its own answer.

```mermaid
classDiagram
    class Car {
        <<abstract>>
        +model
        +rent_cost(days)*
        +label()*
    }
    class Hatchback {
        +rent_cost(days)
        +label()
    }
    class Suv {
        +rent_cost(days)
        +label()
    }
    class ElectricCar {
        +rent_cost(days)
        +label()
    }
    Car <|-- Hatchback
    Car <|-- Suv
    Car <|-- ElectricCar
```

## The problem

In [before_polymorphism.py](code/before_polymorphism.py), two functions check the car's kind. A new kind must be added in both. Forget one, and an electric car costs 0 and is shown as an SUV.

## The idea and code

```python
def cheapest(cars: list[Car], days: int) -> Car:
    if not cars:
        raise ValueError("No cars available")
    return min(cars, key=lambda car: car.rent_cost(days))
```

- Polymorphism means **one call, many behaviours**: `car.rent_cost(days)` runs the method of the actual object.
- `Car` is abstract: it only promises `rent_cost` and `label`, and every kind of car writes its own. No kind's price hides in the parent as a default.
- `cheapest` never asks which kind of car it has. For 2 days the Swift wins; for 10 days the electric car does, because its charging fee is paid once.
- A new kind of car is a new class. `cheapest` stays the same.
- Python does not need a common parent for this. Any object with the right method works, which is called **duck typing**.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_polymorphism.py
python -m pytest tests
```

Full code: [after_polymorphism.py](code/after_polymorphism.py) · Practice: [interview practice](interview.md) · [OOP questions and answers](../qa.md)

## When not to use it

For two simple cases that will not grow, a plain `if` is easier to read.

## Common mistakes

- Checking `isinstance` before calling the method, which brings the `if` chain back.
- Giving the same method a different meaning or return type in one child.
- Expecting overloading: if a class defines a method twice, the last one wins.

## Summary

1. One call, many behaviours.
2. The object decides, not the caller.
3. New behaviour becomes a new class.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[polymorphism_advanced.py](code/polymorphism_advanced.py) covers:

1. duck typing
2. operator overloading, with a `Money` class that checks currency
3. container methods
4. callable objects
5. `singledispatch`
6. null object

## References

- [Duck typing](https://docs.python.org/3/glossary.html#term-duck-typing)
- [Inheritance in Python](https://docs.python.org/3/tutorial/classes.html#inheritance)

---

[← Inheritance](../04-inheritance/README.md) · [All OOP topics](../README.md) · [Composition and UML →](../06-composition-and-uml/README.md)
