# Interview Practice: Python for LLD

Try each task in `code/` before opening the answer.

## 1. A car in service must become available again before it can be rented. Stop `IN_SERVICE` going straight to `RENTED`.

<details><summary>Expected approach</summary>

Keep the allowed moves in one table:

```python
NEXT = {
    CarStatus.AVAILABLE: {CarStatus.RENTED, CarStatus.IN_SERVICE},
    CarStatus.RENTED: {CarStatus.AVAILABLE},
    CarStatus.IN_SERVICE: {CarStatus.AVAILABLE},
}

def move_to(self, status: CarStatus, notifier: Notifier) -> None:
    if status not in NEXT[self.status]:
        raise ValueError(f"Cannot go from {self.status.value} to {status.value}")
    self.status = status
    notifier.send(f"{self.model} {self.plate.number} is now {status.value}")
```

</details>
<details><summary>Follow-up questions</summary>

- **What else can still break the rule?** `car.status = ...` from outside. Use a private field and a read-only property.
- **When would you use the State pattern?** When each status has its own behaviour, not only different next steps.

</details>

## 2. Add a check that a plate has only letters and digits.

<details><summary>Expected approach</summary>

```python
@dataclass(frozen=True)
class Plate:
    number: str

    def __post_init__(self) -> None:
        if not (self.number.isascii() and self.number.isalnum()):
            raise ValueError("Plate must have only letters and digits")
```

</details>
<details><summary>Follow-up questions</summary>

- **When does `__post_init__` run?** Right after the generated `__init__` sets the fields.
- **How would you give a car a new plate?** Create a new one: `replace(plate, number="MH02CD5678")` from `dataclasses`. It runs the check again.

</details>

## 3. The app keeps a rental log: one `Plate` each time a car is rented. Count the rentals per car, using `Plate` as a dictionary key.

<details><summary>Expected approach</summary>

```python
from collections import Counter

rental_log: list[Plate] = [Plate("KA01AB1234"), Plate("MH02CD5678"), Plate("KA01AB1234")]
counts = Counter(rental_log)  # Counter({Plate("KA01AB1234"): 2, Plate("MH02CD5678"): 1})
```

It works because a frozen dataclass with the default `eq` is hashable, as long as its fields are.

</details>
<details><summary>Follow-up questions</summary>

- **What if `Plate` was not frozen?** A dataclass with `eq=True` and `frozen=False` sets `__hash__` to `None`, so using it as a key raises `TypeError`.
- **Why should keys not change?** A changed hash means the dictionary can no longer find the key.

</details>

## 4. The SMS company is down. The car must still be marked as rented. What do you change?

<details><summary>Expected approach</summary>

In `move_to`, the status changes first, so an error from `send` reaches the caller after the car is already updated. Separate the two: save the status, then publish an event, and let a worker send and retry the message.

For a small program, catch the notifier's own error and log it. Do not use a bare `except`.

</details>
<details><summary>Follow-up questions</summary>

- **How did `Protocol` help here?** A fake notifier that raises an error makes this easy to test.
- **What if the program stops before sending?** Store the event in the same transaction as the status. This is the outbox pattern.

</details>

[← Back to the lesson](README.md)
