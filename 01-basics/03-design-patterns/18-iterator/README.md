# Iterator

**Video:** [Iterator in Python](https://youtu.be/MzRQLky5HzI) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** the fleet was a list, and two reports read it by position: first car, second car. Then the company switches to a dict, to find a car by its number plate. The fleet works better, and both reports crash.

```mermaid
classDiagram
    class Fleet {
        -_cars
        +add(plate, model)
        +__iter__()
    }
    report ..> Fleet : for car in fleet
```

## The problem

In [before_iterator.py](code/before_iterator.py), callers use `fleet.cars[0]`, so they know how the cars are stored. When the list becomes a dict, every caller breaks.

## The idea and code

**Let an object give its items one by one, without showing how it stores them.** In Python, this is `__iter__`, and it makes `for` work.

```python
class Fleet:
    def __init__(self) -> None:
        self._cars: dict[str, str] = {}  # plate: model

    def __iter__(self) -> Iterator[str]:
        yield from self._cars.values()
```

- **`__iter__`** is called by `for`, `list()`, `sorted()`, `in` and many others.
- **`yield`** gives one item, waits, and continues when the next one is asked for.
- **The storage is hidden.** If it changes again, only `__iter__` changes.
- Each `for` loop starts from the beginning, because `__iter__` runs again.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_iterator.py
python -m pytest tests
```

Full code: [after_iterator.py](code/after_iterator.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

If your class only wraps a list and adds nothing, use the list. Write `__iter__` when the class hides its storage or has rules of its own.

## Common mistakes

- Returning the internal list, so that callers can change it.
- Looping over a generator twice. The second time it is empty.
- Adding or removing items while looping.

## Summary

1. Give the items one by one, and hide the storage.
2. In Python, write `__iter__` with `yield`.
3. Then `for`, `list()` and `sorted()` all work.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[iterator_advanced.py](code/iterator_advanced.py) covers:

1. **Iterable and iterator** (a book, and a bookmark)
2. **Work only when asked** (generators are lazy)
3. **More than one order** (a method for each way to walk)
4. **Changes during a loop** (loop over a copy)

## References

- [Iterator in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/iterator/python/example)
- [Iterator types](https://docs.python.org/3/library/stdtypes.html#iterator-types)
- [`itertools`](https://docs.python.org/3/library/itertools.html)

---

[← Template Method](../17-template-method/README.md) · [All design patterns](../README.md)
