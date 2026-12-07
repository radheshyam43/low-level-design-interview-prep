# Class and Object

**Video:** [Class and Object in Python](https://youtu.be/ZkvhnQMQzeI) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** a car rental company has many cars. Every car follows the same design: a brand, a model and a km reading. But each real car is different: Asha's Toyota Corolla has driven 150 km, Ravi's Land Rover Defender only 40. The design is the **class**. Each real car is an **object**.

```mermaid
classDiagram
    class Car {
        +brand
        +model
        +km
        +drive(km)
        +describe()
    }
```

In diagrams, `+` means public and `-` means internal.

## The problem

With a dictionary and loose functions, nothing ties the data to its behaviour, and nothing makes sure every car has the same parts. In [before_class_and_object.py](code/before_class_and_object.py), Ravi's car is created without its `km` reading. Nothing complains until `drive()` runs, far from the real mistake.

A class fixes this: `__init__` gives every car a brand, a model and a km reading that starts at 0.

## The idea and code

```python
class Car:
    def __init__(self, brand: str, model: str) -> None:
        self.brand = brand
        self.model = model
        self.km = 0
```

- `__init__` runs when an object is created and sets its starting data.
- `self` is the object the method was called on.
- `brand: str` is a type hint. It helps readers and tools; Python does not check it when the code runs.
- `asha_car = Car("Toyota", "Corolla")` creates one object. Each object has its own `km`.

A class does not catch every typo: Python still allows `asha_car.kms = 10`.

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

- Calling "Toyota" an object. Toyota is a brand: a value of the `brand` attribute (or, later, a child class). An object is one real car, such as Asha's Corolla.
- Writing a list such as `trips = []` under the class, so all cars share one list.
- Forgetting `self`, as in `km += 10` instead of `self.km += 10`.
- Putting everything in one huge class.

## Summary

1. A class is the design; an object is one real thing made from it.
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
