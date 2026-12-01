# Abstraction

**Video:** coming soon

**Story:** you press the **Pay** button. You do not need to know how UPI or the card network works inside. You only need to know that it can pay.

```mermaid
classDiagram
    class PaymentMethod {
        <<abstract>>
        pay(amount)*
    }
    PaymentMethod <|-- UpiPayment
    PaymentMethod <|-- CardPayment
```

## The problem

In [abstraction_before.py](code/abstraction_before.py), `checkout` knows every payment method. Each new one means editing it, and an unknown one silently returns `None`.

## The idea and code

```python
class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount): ...
```

- `checkout` depends only on `pay`, not on how it works.
- `ABC` with `@abstractmethod` stops you creating `PaymentMethod` itself, or a child that forgets `pay`.
- A new payment method is a new class. `checkout` stays the same.

**Abstraction or encapsulation?** Abstraction hides *how it works*. Encapsulation controls *who can change the data*.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/abstraction.py
python -m pytest
```

Full code: [abstraction.py](code/abstraction.py) · Practice: [interview questions](interview-questions.md)

## When not to use it

With one implementation and no second one in sight, an abstract class is extra code. Add it when you need it.

## Common mistakes

- Adding `@abstractmethod` without inheriting from `ABC`, so nothing is enforced.
- Putting details such as `upi_id` in the common interface.
- Checking the type inside `checkout`, which brings the `if` chain back.

## Summary

1. Show what it does; hide how.
2. Callers depend on the common interface.
3. New behaviour becomes a new class.

## References

- [`abc`](https://docs.python.org/3/library/abc.html)
- [`typing.Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol)

---

[← Encapsulation](../02-encapsulation/README.md) · [All OOP topics](../README.md) · [Inheritance →](../04-inheritance/README.md)
