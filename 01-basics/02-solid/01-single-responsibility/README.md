# Single Responsibility

**Video:** [Single Responsibility in Python](https://youtu.be/Ky2GS0LCuR8) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** one person at Asha's rental counter sets the price, writes the bill and texts it to the customer. Asha asks for a new bill layout, and the customer, whose bill says 1100, is then charged 2200. The layout and the price should never have been in the same hands.

```mermaid
classDiagram
    class Rental {
        +model
        +days
        +rate
        +lines()
        +cost()
    }
    class InvoicePrinter {
        +to_text(rental)
    }
    class InvoiceSender {
        +send(phone, text)
    }
    InvoicePrinter ..> Rental
```

## The problem

In [before_single_responsibility.py](code/before_single_responsibility.py), one class sets the price, writes the invoice and sends it. The new layout adds a "Total" line to the same list that `cost()` adds up, so the price goes from 1100 to 2200.

## The idea and code

**A class should have one reason to change.** Ask who would request the change:

| Change | Asked by | Class |
|---|---|---|
| New insurance price | Pricing | `Rental` |
| New bill layout | Front desk | `InvoicePrinter` |
| Email instead of SMS | Customer support | `InvoiceSender` |

```python
class InvoicePrinter:
    def to_text(self, rental: Rental) -> str:
        rows = [f"{name}: {amount}" for name, amount in rental.lines()]
        return "\n".join([rental.model, *rows, f"Total: {rental.cost()}"])
```

- **`Rental`** only knows the price. `lines()` builds a new list each time, so no one can change the price by editing it.
- **`InvoicePrinter`** only knows the layout. It reads the rental and returns text.
- **`InvoiceSender`** only knows how to send. It does not even know what a rental is.

Splitting alone does not stop every bug. It keeps a layout change out of the pricing code, and the fresh list protects the price.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_single_responsibility.py
python -m pytest tests
```

Full code: [after_single_responsibility.py](code/after_single_responsibility.py) · Practice: [interview practice](interview.md) · [SOLID questions and answers](../qa.md)

## When not to use it

Do not split a small class whose parts always change together. More classes also mean more files to read, so split when there are really two reasons to change.

## Common mistakes

- Thinking "one responsibility" means "one method". `Rental` has two methods and one job.
- Splitting so far that one small change touches five classes.
- Moving code into a `RentalManager` or `Utils` class that then does everything.

## Summary

1. One class, one reason to change.
2. To find the reasons, ask who would request each change.
3. Keep together what changes together, and split the rest.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[single_responsibility_advanced.py](code/single_responsibility_advanced.py) covers:

1. finding the reasons to change, and the shared helper trap
2. a repository, to keep saving out of the rental
3. a class that coordinates the steps
4. the same idea for functions
5. when not to split

## References

- [The Single Responsibility Principle, by Robert C. Martin](https://blog.cleancoder.com/uncle-bob/2014/05/08/SingleReponsibilityPrinciple.html)
- [`dataclasses`](https://docs.python.org/3/library/dataclasses.html)

---

[All SOLID topics](../README.md) · [Open/closed →](../02-open-closed/README.md)
