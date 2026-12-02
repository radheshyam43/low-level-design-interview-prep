# Interview Practice: Abstraction

Try each task in `code/` before opening the answer.

## 1. Add `CngEngine` (a car that runs on gas). Which existing code changes?

<details><summary>Expected approach</summary>

```python
class CngEngine(Engine):
    def __init__(self, gas_kg: int) -> None:
        self._gas_kg = gas_kg

    def start(self) -> str:
        if self._gas_kg < 1:
            raise ValueError("Gas cylinder is empty")
        return f"CNG engine running, {self._gas_kg} kg left"
```

`press_start` and the other classes stay the same. Only the code that picks the engine for a car changes.

</details>
<details><summary>Follow-up questions</summary>

- **Many CNG cars can also run on petrol. How would you model that?** A car that holds two engines and switches between them. That is composition, in topic 6.
- **Where should the choice of engine live?** In one place, such as a factory. Not inside `press_start`.

</details>

## 2. Add charging. A petrol engine cannot be plugged in.

<details><summary>Expected approach</summary>

Do not add `charge` to `Engine`, because `PetrolEngine` could not support it. Use a second, smaller abstraction:

```python
class Chargeable(ABC):
    @abstractmethod
    def charge(self, hours: int) -> str: ...
```

`ElectricMotor` implements both. `PetrolEngine` implements only `Engine`.

</details>
<details><summary>Follow-up questions</summary>

- **Which principle is this?** Interface segregation: do not force a class to have methods it cannot support.
- **Why not raise `NotImplementedError` in `PetrolEngine.charge`?** Callers would find out only when it fails. The type should say what is possible.

</details>

## 3. Rewrite `Engine` as a `Protocol`. What changes?

<details><summary>Expected approach</summary>

```python
from typing import Protocol

class Engine(Protocol):
    def start(self) -> str: ...
```

Engine classes no longer need to inherit from it. A type checker verifies that they match.

</details>
<details><summary>Follow-up questions</summary>

- **What do you lose?** A class that only matches the shape, without inheriting, is not checked by Python when you create an object.
- **When is `Protocol` better?** When you cannot change the class, for example one from a library.

</details>

## 4. Paying for a rental booking can time out at the bank. Where do you handle retries?

<details><summary>Expected approach</summary>

Outside the payment classes, in a wrapper that has the same `pay` method. It holds another payment and retries `pay`. The booking code does not change.

Retry only if the request carries an idempotency key, so the customer is not charged twice. The full answer is in [abstraction_advanced.py](code/abstraction_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Which pattern is this wrapper?** Decorator.
- **Which errors should not be retried?** Permanent ones, such as an invalid card number.

</details>

[← Back to the lesson](README.md)
