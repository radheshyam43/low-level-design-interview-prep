# Encapsulation

**Video:** coming soon

**Story:** you cannot open the bank's vault and change your balance. You ask the cashier, and the cashier checks the rules first.

```mermaid
classDiagram
    class Wallet {
        -_balance
        +balance
        +add_money(amount)
        +pay(amount)
    }
```

## The problem

In [before_encapsulation.py](code/before_encapsulation.py), any code can write `wallet.balance = -500`.

## The idea and code

Keep the data inside, and allow changes only through methods that check the rules.

```python
@property
def balance(self) -> int:
    return self._balance
```

- `_balance` tells other programmers "internal, do not touch". Python does not enforce it.
- `@property` without a setter makes `balance` read-only from outside.
- `add_money` and `pay` are the only intended ways to change it, so the rules live in one class.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_encapsulation.py
python -m pytest tests
```

Full code: [after_encapsulation.py](code/after_encapsulation.py) · Practice: [interview practice](interview.md) · [OOP questions and answers](../qa.md)

## When not to use it

A simple record with no rules does not need properties. A `dataclass` is enough.

## Common mistakes

- Adding a setter with no checks for every field.
- Thinking `_balance` is locked. It is only a convention.
- Returning an internal list that callers can then change.

## Summary

1. Keep data and its rules together.
2. Change state through methods that check the rules.
3. Expose only what callers need.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[encapsulation_advanced.py](code/encapsulation_advanced.py) covers:

1. access levels and name mangling (`__code`)
2. properties for checked and calculated values
3. descriptors, to reuse one rule on many fields, and how `@property` works inside
4. read-only views of internal data
5. a thread-safe wallet with a daily limit
6. a transfer between two wallets without deadlock

## References

- [`property`](https://docs.python.org/3/library/functions.html#property)
- [Private variables](https://docs.python.org/3/tutorial/classes.html#private-variables)

---

[← Class and object](../01-class-and-object/README.md) · [All OOP topics](../README.md) · [Abstraction →](../03-abstraction/README.md)
