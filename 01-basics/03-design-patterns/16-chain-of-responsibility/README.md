# Chain of Responsibility

**Video:** [Chain of Responsibility in Python](https://youtu.be/l5b96WL8UDU) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** a customer asks for a discount. The desk may give up to 10%, the manager up to 25%, and the owner up to 50%. Today the manager is on holiday. The app still sends every 20% request to the manager, and the customer waits for an answer that never comes.

```mermaid
classDiagram
    class Approver {
        +name
        +limit
        -_next
        +handle(percent)
    }
    Approver --> Approver : next
```

## The problem

In [before_chain_of_responsibility.py](code/before_chain_of_responsibility.py), one function knows every person and every limit. When the manager is away, nothing passes the request on, because the order is fixed in the code.

## The idea and code

**Line up the handlers. Each one handles the request, or passes it to the next.**

```python
class Approver:
    def __init__(
        self, name: str, limit: int, next_one: "Approver | None" = None
    ) -> None:
        self.name = name
        self.limit = limit
        self._next = next_one

    def handle(self, percent: int) -> str:
        if percent <= self.limit:
            return f"{self.name} approved {percent}%"
        if self._next is None:
            return f"Nobody can approve {percent}%"
        return self._next.handle(percent)
```

- **Each approver** knows only its own limit and the next person.
- **The order is data.** With the manager away, connect the desk directly to the owner.
- **The end of the chain** has a clear answer, so no request is lost.
- The customer asks the first one, and does not know who will answer.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_chain_of_responsibility.py
python -m pytest tests
```

Full code: [after_chain_of_responsibility.py](code/after_chain_of_responsibility.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

If one known handler always does the work, call it directly. A dict is better when the choice is a simple lookup.

## Common mistakes

- Forgetting the end of the chain, so the result is a silent `None`.
- Connecting the chain in a circle.
- Putting the handlers in the wrong order. If the owner is first, the owner gets every request.

## Summary

1. Handlers in a line.
2. Each one handles the request or passes it on.
3. Always decide what happens at the end.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[chain_of_responsibility_advanced.py](code/chain_of_responsibility_advanced.py) covers:

1. **A list of functions** (the short Python version)
2. **Checks before the work** (stop at the first problem, or collect them all)
3. **Middleware** (each layer runs before and after the next one)

## References

- [Chain of Responsibility in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/chain-of-responsibility/python/example)

---

[← Command](../15-command/README.md) · [All design patterns](../README.md) · [Template Method →](../17-template-method/README.md)
