# Command

**Video:** [Command in Python](https://youtu.be/I5lVzlnI0u0) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** Ravi changes the Corolla's price from 500 to 50 by mistake. He wants to press "undo", but the app has no idea what the old price was. Nobody wrote it down.

```mermaid
classDiagram
    class Command {
        <<abstract>>
        +do()*
        +undo()*
    }
    class SetPrice {
        -_prices
        -_car
        -_new
        -_old
        +do()
        +undo()
    }
    class History {
        -_done
        +run(command)
        +undo()
    }
    Command <|-- SetPrice
    History o-- Command
```

## The problem

In [before_command.py](code/before_command.py), the price is changed directly. After the call, nothing in the program remembers what happened, so it cannot be undone.

## The idea and code

**Turn an action into an object.** An object can be kept in a list, undone, repeated, or run later.

```python
class SetPrice(Command):
    def __init__(
        self, prices: dict[str, int], car: str, new: int
    ) -> None:
        self._prices = prices
        self._car = car
        self._new = new
        self._old = 0

    def do(self) -> None:
        self._old = self._prices[self._car]
        self._prices[self._car] = self._new

    def undo(self) -> None:
        self._prices[self._car] = self._old
```

- **`SetPrice`** knows what to change. `do()` first saves the old price.
- **`undo()`** puts the old price back.
- **`History`** runs commands and remembers them. It does not know what they do.
- A new action, such as adding a car, is a new command class. `History` stays the same.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_command.py
python -m pytest tests
```

Full code: [after_command.py](code/after_command.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

If you never need undo, a queue or a log of actions, call the method directly.

## Common mistakes

- Saving the old value when the command is created. It may change before the command runs.
- Adding a command to the history before it has worked.
- Trying to undo things that cannot be undone, such as a sent SMS. Send a correction instead.

## Summary

1. An action becomes an object with `do()` and `undo()`.
2. The command remembers what it needs to go back.
3. The history only runs and stores commands.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[command_advanced.py](code/command_advanced.py) covers:

1. **Undo and redo** (two lists)
2. **Many commands as one** (all of them work, or none)
3. **Run it later** (a queue of commands)
4. **Commands as data** (save them, and send them to another program)

## References

- [Command in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/command/python/example)
- [`collections.deque`](https://docs.python.org/3/library/collections.html#collections.deque)

---

[← State](../14-state/README.md) · [All design patterns](../README.md) · [Chain of Responsibility →](../16-chain-of-responsibility/README.md)
