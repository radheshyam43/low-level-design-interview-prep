# Composition and UML

**Video:** [Composition and UML in Python](https://youtu.be/X_52sqV2W-4) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** the rental company converts its old petrol Corolla to electric. It is still the same car, with the same 45,000 km on it. Only its engine changed.

```mermaid
classDiagram
    class Car {
        +model
        +engine
        +km
        +swap_engine(engine)
        +range_km(percent_full)
    }
    class Engine {
        +kind
        +km_per_percent
    }
    Car o-- Engine : has an
```

## The problem

In [before_composition.py](code/before_composition.py), the engine type is part of the class. To convert the car, we create a new object, and its 45,000 km are lost.

## The idea and code

```python
class Car:
    def __init__(self, model: str, engine: Engine) -> None:
        self.model = model
        self.engine = engine

    def range_km(self, percent_full: int) -> int:
        return percent_full * self.engine.km_per_percent
```

- A car **has an** engine, so the engine is a separate object.
- The car asks the engine how far it goes per percent of a full tank or battery. This is called **delegation**.
- "Use composition" usually means any "has a" design. In UML, strict composition also means ownership. This engine is created outside and can be swapped, so the diagram shows aggregation.

## Class relationships in UML

| Relationship | Meaning | Example | Arrow |
|---|---|---|---|
| Inheritance | is a | `ElectricCar` is a `Car` | `<\|--` |
| Realization | implements an interface | `PetrolEngine` implements `Engine` | `<\|..` |
| Association | knows | `Car` knows its owner, a `Customer` | `-->` |
| Aggregation | has, but does not own | `Garage` has `Car`s | `o--` |
| Composition | owns | `Car` owns its `Wheel`s | `*--` |
| Dependency | uses for a moment | `Car.service_report` uses a `ServiceCenter` | `..>` |

```mermaid
classDiagram
    Car --> Customer : association
    Car *-- Wheel : composition
    Garage o-- Car : aggregation
    Car ..> ServiceCenter : dependency
```

See these four in code: [relationships.py](code/relationships.py). Python does not enforce ownership; the arrows show what the design intends.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_composition.py
python code/relationships.py
python -m pytest tests
```

Full code: [after_composition.py](code/after_composition.py) · Practice: [interview practice](interview.md) · [OOP questions and answers](../qa.md)

## When not to use it

When "is a" is true and never changes, inheritance can be simpler.

## Common mistakes

- Making a new subclass for every combination, such as `AutomaticElectricSuv`.
- Reaching deep into parts, as in `rental.car.engine.km_per_percent`.
- Arguing over aggregation or composition. Ask who creates it and who owns it.

## Summary

1. "Is a" suggests inheritance; "has a" suggests composition.
2. Parts can be swapped without losing the whole.
3. UML arrows show who knows, owns or uses whom.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[composition_advanced.py](code/composition_advanced.py) covers:

1. class explosion
2. delegation
3. dependency injection
4. ownership
5. snapshots
6. a tree of parts

## References

- [Mermaid: class diagrams](https://mermaid.js.org/syntax/classDiagram.html)
- [`dataclasses`](https://docs.python.org/3/library/dataclasses.html)

---

[← Polymorphism](../05-polymorphism/README.md) · [All OOP topics](../README.md) · [Python for LLD →](../07-python-for-lld/README.md)
