# Open/Closed

**Video:** [Open/Closed in Python](https://youtu.be/1UDcUfNDdQs) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** Asha's rental company adds a new offer every month. Each time, someone edits the same pricing code. This month they announced a student discount and forgot the edit, so students paid the full price and nobody saw an error.

```mermaid
classDiagram
    class PriceCalculator {
        +total(rent, discount)
    }
    class Discount {
        <<abstract>>
        +amount(rent)*
    }
    PriceCalculator ..> Discount
    Discount <|-- WeekendDiscount
    Discount <|-- LongTripDiscount
    Discount <|-- StudentDiscount
```

## The problem

In [before_open_closed.py](code/before_open_closed.py), every offer is an `if` inside `total()`. A new offer means editing code that already works, and a forgotten offer quietly gives the full price.

## The idea and code

**Open for extension, closed for modification.** Add a feature by adding new code, not by editing code that already works.

```python
class Discount(ABC):
    @abstractmethod
    def amount(self, rent: int) -> int: ...


class PriceCalculator:
    def total(self, rent: int, discount: Discount) -> int:
        return rent - discount.amount(rent)
```

- **`Discount`** is the part that changes, behind one small interface.
- **`PriceCalculator`** is the part that stays the same. It never asks which discount it has.
- **`StudentDiscount`** is a new class. Nothing else in the pricing code is edited.
- You cannot forget it quietly: there is no `StudentDiscount` to pass in until someone writes it.

Some code must still choose which discount to use. Keep that choice in one place. The advanced file shows how.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_open_closed.py
python -m pytest tests
```

Full code: [after_open_closed.py](code/after_open_closed.py) · Practice: [interview practice](interview.md) · [SOLID questions and answers](../qa.md)

## When not to use it

Two cases that rarely change are clearer as a plain `if`. Wait until real new cases arrive, because they show you what really varies.

## Common mistakes

- Thinking "closed" means you may never edit a class. Fixing a bug is fine.
- Replacing one `if` chain with `isinstance` checks, which is the same chain again.
- Creating an interface for every class, in case it changes one day.

## Summary

1. Find the part that keeps changing.
2. Put it behind a small interface.
3. Add new cases as new classes.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[open_closed_advanced.py](code/open_closed_advanced.py) covers:

1. three ways to extend: a class, a function, or data
2. combining discounts
3. a registry that turns a name into a rule
4. listeners, for code that reacts to an event
5. when an `if` is fine

## References

- [The Open Closed Principle, by Robert C. Martin](https://blog.cleancoder.com/uncle-bob/2014/05/12/TheOpenClosedPrinciple.html)
- [`abc`](https://docs.python.org/3/library/abc.html)

---

[← Single responsibility](../01-single-responsibility/README.md) · [All SOLID topics](../README.md) · [Liskov substitution →](../03-liskov-substitution/README.md)
