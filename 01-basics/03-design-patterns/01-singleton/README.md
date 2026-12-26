# Singleton

**Video:** [Singleton in Python](https://youtu.be/KboaaaRSpkI) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** the rental company keeps its settings, such as the tax rate, in one notice on the office wall. One day someone makes a copy for the billing room. The tax rate changes on the wall, but the copy still shows the old one, and every bill is wrong.

```mermaid
classDiagram
    class Settings {
        -_instance$
        +tax_percent
        +__new__()$
    }
    FrontDesk ..> Settings
    Billing ..> Settings
```

## The problem

In [before_singleton.py](code/before_singleton.py), each call to `Settings()` makes a new object. The front desk changes the tax to 12, and billing still uses 5.

## The idea and code

**Make sure a class has only one object, and give everyone the same one.**

```python
class Settings:
    _instance: "Settings | None" = None

    def __new__(cls) -> "Settings":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.tax_percent = 5
        return cls._instance
```

- **`__new__`** creates the object, before `__init__` runs. Here it creates one only the first time.
- **`_instance`** belongs to the class, so every call sees the same one.
- The starting values are set in `__new__`. In `__init__` they would be reset on every `Settings()` call.
- In Python, a module is loaded once, so a plain object in a module is often enough. The advanced file compares the two.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_singleton.py
python -m pytest tests
```

Full code: [after_singleton.py](code/after_singleton.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

Do not use it only to avoid passing an object around. Hidden shared state makes code hard to test. Create one object where the app starts and pass it in, as in [dependency inversion](../../02-solid/05-dependency-inversion/README.md).

## Common mistakes

- Setting the values in `__init__`, which runs on every call and resets them.
- Forgetting that two threads can both see `_instance is None`.
- Using it for things that may need a second copy later, such as a database connection.

## Summary

1. One class, one object, shared by everyone.
2. Set it up once, in `__new__`.
3. Prefer a module-level object, or passing the object in.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[singleton_advanced.py](code/singleton_advanced.py) covers:

1. **The `__init__` trap** (it runs on every call, and resets the values)
2. **Simpler ways in Python** (a module object, or a cached function)
3. **Threads** (two threads must not create two objects)
4. **Pass it in instead** (one object, without hidden shared state)

## References

- [Singleton in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/singleton/python/example)
- [`object.__new__`](https://docs.python.org/3/reference/datamodel.html#object.__new__)

---

[All design patterns](../README.md) · [Factory →](../02-factory/README.md)
