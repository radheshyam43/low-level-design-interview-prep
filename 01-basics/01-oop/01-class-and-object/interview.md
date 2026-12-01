# Interview Practice: Class and Object

Try each task in `code/` before opening the answer.

## 1. Add `remove_item(name)` to `Order`. What if the item is missing?

<details><summary>Expected approach</summary>

Remove the first match, and raise an error if there is none. Failing silently would hide the caller's mistake.

```python
def remove_item(self, name: str) -> None:
    for index, (item, _) in enumerate(self.items):
        if item == name:
            del self.items[index]
            return
    raise ValueError(f"{name} is not in the order")
```

</details>
<details><summary>Follow-up questions</summary>

- **Why return right after `del`?** It stops the loop, so the list is not walked after being changed.
- **What if the same dish was added twice?** Only the first goes. Store a quantity per dish if the customer must remove all of them.

</details>

## 2. Replace the `(name, price)` tuple with a small class.

<details><summary>Expected approach</summary>

A frozen dataclass names the fields and stops accidental changes.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Item:
    name: str
    price: int
```

`Order.items` becomes `list[Item]`, and `total` uses `item.price`.

</details>
<details><summary>Follow-up questions</summary>

- **What does `@dataclass` generate here?** `__init__`, `__repr__`, `__eq__`, and because it is frozen, `__hash__`.
- **Why store the price as `int`?** Whole rupees or paise avoid floating-point rounding. `Decimal` also works.

</details>

## 3. This code has a bug. Find it: `class Order: items = []`

<details><summary>Expected approach</summary>

`items` belongs to the class, so every order shares one list. Create it per object, inside `__init__`:

```python
def __init__(self, customer: str) -> None:
    self.customer = customer
    self.items = []
```

</details>
<details><summary>Follow-up questions</summary>

- **When is a class attribute correct?** For a value that all objects share, such as `TAX_PERCENT = 5`.
- **Is `def __init__(self, items=[])` safe?** No. The default list is created once and shared between calls. Use `None` and create a new list inside.

</details>

## 4. Print an order as `Order(Asha, 110)`.

<details><summary>Expected approach</summary>

Define `__repr__`:

```python
def __repr__(self) -> str:
    return f"Order({self.customer}, {self.total()})"
```

</details>
<details><summary>Follow-up questions</summary>

- **`__repr__` or `__str__`?** `__repr__` is for developers, `__str__` for users. `print` uses `__str__`, and falls back to `__repr__`.
- **Should two orders with the same items be equal?** Usually not. An order has its own identity, so compare by order ID.

</details>

[← Back to the lesson](README.md)
