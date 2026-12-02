# Polymorphism

**Video:** coming soon

**Story:** at checkout, the app asks every offer the same question: "how much do you take off?" Each offer works out its own answer.

```mermaid
classDiagram
    class Offer {
        +discount(total)
        +message()
    }
    class FlatOffer {
        +discount(total)
        +message()
    }
    class PercentOffer {
        +discount(total)
        +message()
    }
    Offer <|-- FlatOffer
    Offer <|-- PercentOffer
```

## The problem

In [before_polymorphism.py](code/before_polymorphism.py), two functions check the offer's kind. A new offer must be added in both, and forgetting one shows the customer a wrong message.

## The idea and code

```python
def best_offer(offers: list[Offer], total: int) -> Offer:
    return max(offers, key=lambda offer: offer.discount(total), default=Offer())
```

- Polymorphism means **one call, many behaviours**: `offer.discount(total)` runs the method of the actual object.
- `best_offer` never asks which kind of offer it has.
- A new offer is a new class. `best_offer` stays the same.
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
