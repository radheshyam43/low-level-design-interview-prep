# Interview Practice: Abstraction

Try each task in `code/` before opening the answer.

## 1. Add `CashPayment`. Which existing code changes?

<details><summary>Expected approach</summary>

```python
class CashPayment(PaymentMethod):
    def pay(self, amount: int) -> str:
        return f"Collect {amount} in cash"
```

`checkout` and the other classes stay the same. Only the code that picks the payment method changes.

</details>
<details><summary>Follow-up questions</summary>

- **Is cash really "paid" at checkout?** No, it is collected later. The contract may need a status such as paid or pending.
- **Where should the choice of method live?** In one place, such as a factory. Not inside `checkout`.

</details>

## 2. Add refunds. Cash orders cannot be refunded online.

<details><summary>Expected approach</summary>

Do not add `refund` to `PaymentMethod`, because `CashPayment` could not support it. Use a second, smaller abstraction:

```python
class Refundable(ABC):
    @abstractmethod
    def refund(self, amount: int) -> str: ...
```

`UpiPayment` implements both. `CashPayment` implements only `PaymentMethod`.

</details>
<details><summary>Follow-up questions</summary>

- **Which principle is this?** Interface segregation: do not force a class to have methods it cannot support.
- **Why not raise `NotImplementedError` in `CashPayment.refund`?** Callers would find out only when it fails. The type should say what is possible.

</details>

## 3. Rewrite `PaymentMethod` as a `Protocol`. What changes?

<details><summary>Expected approach</summary>

```python
from typing import Protocol

class PaymentMethod(Protocol):
    def pay(self, amount: int) -> str: ...
```

Payment classes no longer need to inherit from it. A type checker verifies that they match.

</details>
<details><summary>Follow-up questions</summary>

- **What do you lose?** A class that only matches the shape, without inheriting, is not checked by Python when you create an object.
- **When is `Protocol` better?** When you cannot change the class, for example one from a library.

</details>

## 4. The bank can time out. Where do you handle retries?

<details><summary>Expected approach</summary>

Outside the payment classes, in a wrapper that is also a `PaymentMethod`. It holds another method and retries `pay`. `checkout` does not change.

Retry only if the request carries an idempotency key, so the customer is not charged twice.

</details>
<details><summary>Follow-up questions</summary>

- **Which pattern is this wrapper?** Decorator.
- **Which errors should not be retried?** Permanent ones, such as an invalid UPI ID.

</details>

[← Back to the lesson](README.md)
