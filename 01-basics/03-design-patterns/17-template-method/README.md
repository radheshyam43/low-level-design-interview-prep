# Template Method

**Video:** [Template Method in Python](https://youtu.be/DE2UZef8cBA) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** the workshop services petrol and electric cars. The steps are nearly the same: inspect, do the main work, test drive. The electric version was copied from the petrol one, and one step was lost. Electric cars go back to customers without a test drive.

```mermaid
classDiagram
    class CarService {
        <<abstract>>
        +run()
        +inspect()
        +main_work()*
        +test_drive()
    }
    CarService <|-- PetrolService
    CarService <|-- ElectricService
```

## The problem

In [before_template_method.py](code/before_template_method.py), both classes repeat all the steps. The electric one has no test drive, and nothing shows that it is missing.

## The idea and code

**Write the order of the steps once, in the parent. Let each child fill in only the step that differs.**

```python
class CarService(ABC):
    def run(self) -> list[str]:
        return [self.inspect(), self.main_work(), self.test_drive()]

    def inspect(self) -> str:
        return "inspect"

    @abstractmethod
    def main_work(self) -> str: ...

    def test_drive(self) -> str:
        return "test drive"
```

- **`run()`** is the template method. It fixes the steps and their order.
- **`main_work()`** is abstract, so every child must write it.
- **`inspect()`** and **`test_drive()`** are shared, and cannot be forgotten.
- The parent calls the child's code, and not the other way round.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_template_method.py
python -m pytest tests
```

Full code: [after_template_method.py](code/after_template_method.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

If the steps differ a lot, or the varying part must change while the app runs, use [Strategy](../12-strategy/README.md). It uses composition, which is more flexible.

## Common mistakes

- Overriding `run()` in a child. Then the order is no longer fixed.
- Having so many abstract steps that each child writes almost everything.
- Not saying which methods a child may override.

## Summary

1. The parent owns the order.
2. The children fill in the steps that differ.
3. Shared steps are written once.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[template_method_advanced.py](code/template_method_advanced.py) covers:

1. **Hooks** (optional steps with a safe default)
2. **Steps that must always run** (try and finally in the parent)
3. **The same thing with functions** (composition, not inheritance)

## References

- [Template Method in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/template-method/python/example)
- [`typing.final`](https://docs.python.org/3/library/typing.html#typing.final)

---

[← Chain of Responsibility](../16-chain-of-responsibility/README.md) · [All design patterns](../README.md) · [Iterator →](../18-iterator/README.md)
