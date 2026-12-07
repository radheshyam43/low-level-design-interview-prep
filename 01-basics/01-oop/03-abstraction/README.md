# Abstraction

**Video:** [Abstraction in Python](https://youtu.be/Me70nB7QUnI) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** you press the **Start** button. You do not need to know if a petrol engine or an electric motor is inside, or how it checks fuel or battery. You only need to know that it can start.

```mermaid
classDiagram
    class Engine {
        <<abstract>>
        +start()*
    }
    class PetrolEngine {
        -_check_fuel()
        +start()
    }
    class ElectricMotor {
        -_check_battery()
        -_range_km()
        +start()
    }
    Engine <|-- PetrolEngine
    Engine <|-- ElectricMotor
```

## The problem

In [before_abstraction.py](code/before_abstraction.py), `start` knows how to check fuel and battery. Each new engine adds more of these details, and an unknown one returns a message that is easy to miss.

## The idea and code

```python
class Engine(ABC):
    @abstractmethod
    def start(self) -> str: ...


class PetrolEngine(Engine):
    def start(self) -> str:
        self._check_fuel()  # hidden step
        return f"Petrol engine running, {self._fuel_litres} litres left"
```

- `press_start` calls only `start`. The steps inside, such as `_check_fuel`, stay hidden in each class.
- `ABC` with `@abstractmethod` stops you creating `Engine` itself, or a child that forgets `start`.
- A new engine is a new class. `press_start` stays the same.

**Abstraction or encapsulation?** Abstraction hides *how it works*. Encapsulation controls *who can change the data*.

**Abstraction or polymorphism?** Abstraction is the simple `start` that hides the steps. Polymorphism is the same `start` call behaving differently for each class. This example uses both.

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
- Putting details such as `battery_percent` in the common interface.
- Checking the type inside `press_start`, which brings the `if` chain back.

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
6. a retry wrapper that never charges a booking twice

## References

- [`abc`](https://docs.python.org/3/library/abc.html)
- [`typing.Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol)

---

[← Encapsulation](../02-encapsulation/README.md) · [All OOP topics](../README.md) · [Inheritance →](../04-inheritance/README.md)
