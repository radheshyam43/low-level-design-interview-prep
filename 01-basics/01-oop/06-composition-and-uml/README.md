# Composition and UML

**Video:** coming soon

**Story:** Ravi starts his shift on a cycle, then borrows a bike. He is still Ravi, with the same 5 deliveries. Only his vehicle changed.

```mermaid
classDiagram
    class DeliveryPartner {
        +name
        +vehicle
        +switch_to(vehicle)
        +delivery_time(km)
    }
    class Vehicle {
        +name
        +minutes_per_km
    }
    DeliveryPartner o-- Vehicle : has a
```

## The problem

In [before_composition.py](code/before_composition.py), the vehicle is part of the class. To switch, we create a new object, and Ravi loses his deliveries.

## The idea and code

```python
class DeliveryPartner:
    def __init__(self, name: str, vehicle: Vehicle) -> None:
        self.name = name
        self.vehicle = vehicle

    def delivery_time(self, km: int) -> int:
        return km * self.vehicle.minutes_per_km
```

- A partner **has a** vehicle, so the vehicle is a separate object.
- The partner asks the vehicle for its speed. This is called **delegation**.
- "Use composition" usually means any "has a" design. In UML, strict composition also means ownership. Ravi's vehicle is created outside and can be swapped, so the diagram shows aggregation.

## Class relationships in UML

| Relationship | Meaning | Example | Arrow |
|---|---|---|---|
| Inheritance | is a | `CycleRider` is a `DeliveryPartner` | `<\|--` |
| Realization | implements an interface | `UpiPayment` implements `PaymentMethod` | `<\|..` |
| Association | knows | `Order` knows its `Customer` | `-->` |
| Aggregation | has, but does not own | `Restaurant` has `Cook`s | `o--` |
| Composition | owns | `Order` owns its `OrderLine`s | `*--` |
| Dependency | uses for a moment | `Order.receipt` uses a `ReceiptPrinter` | `..>` |

```mermaid
classDiagram
    Order --> Customer : association
    Order *-- OrderLine : composition
    Restaurant o-- Cook : aggregation
    Order ..> ReceiptPrinter : dependency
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

- Making a new subclass for every combination, such as `NightBikeRider`.
- Reaching deep into parts, as in `order.partner.vehicle.minutes_per_km`.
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
