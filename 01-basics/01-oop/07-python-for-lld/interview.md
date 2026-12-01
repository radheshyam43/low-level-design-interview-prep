# Interview Practice: Python for LLD

Try each task in `code/` before opening the answer.

## 1. Stop an order moving from `DELIVERED` back to `PLACED`.

<details><summary>Expected approach</summary>

Keep the allowed moves in one table:

```python
NEXT = {
    OrderStatus.PLACED: {OrderStatus.PREPARING},
    OrderStatus.PREPARING: {OrderStatus.DELIVERED},
    OrderStatus.DELIVERED: set(),
}

def move_to(self, status: OrderStatus, notifier: Notifier) -> None:
    if status not in NEXT[self.status]:
        raise ValueError(f"Cannot go from {self.status.value} to {status.value}")
    self.status = status
    notifier.send(f"{self.customer}, your order is {status.value}")
```

</details>
<details><summary>Follow-up questions</summary>

- **What else can still break the rule?** `order.status = ...` from outside. Use a private field and a read-only property.
- **When would you use the State pattern?** When each status has its own behaviour, not only different next steps.

</details>

## 2. Add a check that an item's price is positive.

<details><summary>Expected approach</summary>

```python
@dataclass(frozen=True)
class Item:
    name: str
    price: int

    def __post_init__(self) -> None:
        if self.price <= 0:
            raise ValueError("Price must be positive")
```

</details>
<details><summary>Follow-up questions</summary>

- **When does `__post_init__` run?** Right after the generated `__init__` sets the fields.
- **How would you change a frozen item's price?** Create a new one: `replace(item, price=90)` from `dataclasses`. It runs the check again.

</details>

## 3. Count the dishes in an order using `Item` as a dictionary key.

<details><summary>Expected approach</summary>

```python
from collections import Counter

counts = Counter(order.items)
```

It works because a frozen dataclass with the default `eq` is hashable, as long as its fields are.

</details>
<details><summary>Follow-up questions</summary>

- **What if `Item` was not frozen?** A dataclass with `eq=True` and `frozen=False` sets `__hash__` to `None`, so using it as a key raises `TypeError`.
- **Why should keys not change?** A changed hash means the dictionary can no longer find the key.

</details>

## 4. The SMS company is down. The order must still be marked as delivered. What do you change?

<details><summary>Expected approach</summary>

In `move_to`, the status changes first, so an error from `send` reaches the caller after the order is already updated. Separate the two: save the status, then publish an event, and let a worker send and retry the message.

For a small program, catch the notifier's own error and log it. Do not use a bare `except`.

</details>
<details><summary>Follow-up questions</summary>

- **How did `Protocol` help here?** A fake notifier that raises an error makes this easy to test.
- **What if the program stops before sending?** Store the event in the same transaction as the status. This is the outbox pattern.

</details>

[← Back to the lesson](README.md)
