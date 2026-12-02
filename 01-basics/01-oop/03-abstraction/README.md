# Abstraction

**Video:** coming soon

**Story:** you press the **Pay** button. You do not need to know how UPI or the card network works inside. You only need to know that it can pay.

```mermaid
classDiagram
    class PaymentMethod {
        <<abstract>>
        +pay(amount)*
    }
    class UpiPayment {
        -_check_id()
        +pay(amount)
    }
    class CardPayment {
        -_check_number()
        -_last_four()
        +pay(amount)
    }
    PaymentMethod <|-- UpiPayment
    PaymentMethod <|-- CardPayment
```

## The problem

In [before_abstraction.py](code/before_abstraction.py), `checkout` knows how to check a UPI ID and a card number. Each new method adds more of these details, and an unknown one returns a message that is easy to miss.

## The idea and code

```python
class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: int) -> str: ...


class UpiPayment(PaymentMethod):
    def pay(self, amount: int) -> str:
        self._check_id()  # hidden step
        return f"Paid {amount} from {self._upi_id}"
```

- `checkout` calls only `pay`. The steps inside, such as `_check_id`, stay hidden in each class.
- `ABC` with `@abstractmethod` stops you creating `PaymentMethod` itself, or a child that forgets `pay`.
- A new payment method is a new class. `checkout` stays the same.

**Abstraction or encapsulation?** Abstraction hides *how it works*. Encapsulation controls *who can change the data*.

**Abstraction or polymorphism?** Abstraction is the simple `pay` that hides the steps. Polymorphism is the same `pay` call behaving differently for each class. This example uses both.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_abstraction.py
python -m pytest tests
```

Full code: [after_abstraction.py](code/after_abstraction.py) · Practice: [interview practice](interview.md) · [OOP questions and answers](../qa.md)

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

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[abstraction_advanced.py](code/abstraction_advanced.py) covers:

1. template method
2. abstract properties
3. small interfaces
4. `ABC` or `Protocol`
5. own error types
6. a retry wrapper that never charges twice

## References

- [`abc`](https://docs.python.org/3/library/abc.html)
- [`typing.Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol)

---

[← Encapsulation](../02-encapsulation/README.md) · [All OOP topics](../README.md) · [Inheritance →](../04-inheritance/README.md)
