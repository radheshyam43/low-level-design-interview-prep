# Decorator

**Video:** [Decorator in Python](https://youtu.be/7j4phm_PqB8) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** every rental can have extras: GPS, a child seat, a roof box. Ravi makes one class per combination. Three extras already need seven classes, and then a family asks for two child seats.

```mermaid
classDiagram
    class Rental {
        <<abstract>>
        +cost()*
        +label()*
    }
    class Extra {
        <<abstract>>
        -_rental
    }
    class Gps {
        +cost()
        +label()
    }
    class ChildSeat {
        +cost()
        +label()
    }
    Rental <|-- BasicRental
    Rental <|-- Extra
    Extra o-- Rental : wraps
    Extra <|-- Gps
    Extra <|-- ChildSeat
```

## The problem

In [before_decorator.py](code/before_decorator.py), each mix of extras is its own class. The classes multiply, the prices are repeated, and two child seats are not possible at all.

## The idea and code

**Wrap an object in another object with the same interface, and add a little.** Wrap it again to add more.

```python
class Extra(Rental):
    def __init__(self, rental: Rental) -> None:
        self._rental = rental


class Gps(Extra):
    def cost(self) -> int:
        return self._rental.cost() + 100

    def label(self) -> str:
        return f"{self._rental.label()} + GPS"


rental = ChildSeat(ChildSeat(Gps(BasicRental("Corolla", 1000))))
```

- **`Extra`** holds a rental, and is a rental itself. So it can wrap any rental, even one that is already wrapped.
- **Each extra** adds its own price, and asks the inner rental for the rest.
- **Any mix works**, in any number, with one class per extra.

This is the decorator **pattern**. Python's `@decorator` syntax wraps a function in a similar way. The advanced file shows both.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_decorator.py
python -m pytest tests
```

Full code: [after_decorator.py](code/after_decorator.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

If extras only add a price and a name, a list of extras inside `Rental` is simpler. Wrapping is worth it when each layer changes behaviour.

## Common mistakes

- Forgetting to call the inner object, so its price is lost.
- Checking `isinstance(rental, Gps)`. It sees only the outer layer.
- Ignoring the order. "10% off, then add 100" is not "add 100, then 10% off".

## Summary

1. The wrapper has the same interface as what it wraps.
2. It calls the inner object, and adds its own part.
3. One class per extra, and any mix of them.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[decorator_advanced.py](code/decorator_advanced.py) covers:

1. **The order matters** (the same layers can give two prices)
2. **Behaviour, not only prices** (count, remember or retry)
3. **Python's @ syntax** (the same idea for a function)
4. **A decorator with settings** (one more level of functions)

## References

- [Decorator in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/decorator/python/example)
- [`functools.wraps`](https://docs.python.org/3/library/functools.html#functools.wraps)

---

[← Adapter](../06-adapter/README.md) · [All design patterns](../README.md) · [Facade →](../08-facade/README.md)
