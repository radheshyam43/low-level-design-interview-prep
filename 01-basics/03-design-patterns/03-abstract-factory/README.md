# Abstract Factory

**Video:** [Abstract Factory in Python](https://youtu.be/SUZz1i8jz2k) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** with every car, the customer gets a card to pay for energy: a fuel card for a petrol car, a charging card for an electric one. One busy morning, Ravi hands out an electric car with a fuel card. Both are fine alone, but together they are useless.

```mermaid
classDiagram
    class RentalKit {
        <<abstract>>
        +make_car()*
        +make_card()*
    }
    RentalKit <|-- PetrolKit
    RentalKit <|-- ElectricKit
    RentalKit ..> Car : creates
    RentalKit ..> Card : creates
```

## The problem

In [before_abstract_factory.py](code/before_abstract_factory.py), the car and the card are chosen separately. Nothing stops a mix that does not work.

## The idea and code

**Create a whole family of matching objects through one factory.** You choose the family once, and everything it makes fits together.

```python
class RentalKit(ABC):
    @abstractmethod
    def make_car(self) -> Car: ...

    @abstractmethod
    def make_card(self) -> Card: ...


def hand_over(kit: RentalKit) -> str:
    return f"{kit.make_car().name} with {kit.make_card().name}"
```

- **`RentalKit`** is the abstract factory: one method for each thing in the family.
- **`PetrolKit`** and **`ElectricKit`** each make a matching pair.
- **`hand_over()`** receives one kit, so it cannot mix two families.

A [factory](../02-factory/README.md) creates one object. An abstract factory creates a matching set.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_abstract_factory.py
python -m pytest tests
```

Full code: [after_abstract_factory.py](code/after_abstract_factory.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

If there is only one kind of object to create, or the objects do not have to match, a simple factory is enough.

## Common mistakes

- Using it for one product. That is only a factory with extra classes.
- Creating one part by hand, next to the kit. The mix-up is then possible again.
- Forgetting that a new product, such as a toll tag, means editing every kit.

## Summary

1. One factory makes a whole matching family.
2. Choose the family once.
3. A new family is easy to add. A new product is not.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[abstract_factory_advanced.py](code/abstract_factory_advanced.py) covers:

1. **Choose the family once** (one decision, at the start of the app)
2. **A shorter version** (a dataclass that holds the functions)
3. **The hard part** (a new product changes every kit)

## References

- [Abstract Factory in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/abstract-factory/python/example)
- [`abc`](https://docs.python.org/3/library/abc.html)

---

[← Factory](../02-factory/README.md) · [All design patterns](../README.md) · [Builder →](../04-builder/README.md)
