# Prototype

**Video:** [Prototype in Python](https://youtu.be/iyjLTM4MzGg) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** Asha has a standard holiday package: a Corolla, 3 days, GPS. For each customer, the desk copies it and makes small changes. One customer adds a child seat, and suddenly every new package has a child seat. The copy was not a real copy.

```mermaid
classDiagram
    class Package {
        +car
        +days
        +extras
        +clone() Package
    }
    Package ..> Package : clones
```

## The problem

In [before_prototype.py](code/before_prototype.py), `copy.copy()` makes a new `Package`, but both packages share one `extras` list. Adding to one changes the other.

## The idea and code

**Create a new object by copying a ready-made one, and then change the copy.** The copy must not share anything that can change.

```python
@dataclass
class Package:
    car: str
    days: int
    extras: list[str] = field(default_factory=list)

    def clone(self) -> "Package":
        return deepcopy(self)
```

- **The prototype** is the ready-made object: here, the holiday package.
- **`clone()`** gives a new one, so the caller does not need to know how it is made.
- **`deepcopy`** also copies the objects inside. **`copy`** copies only the outer object.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_prototype.py
python -m pytest tests
```

Full code: [after_prototype.py](code/after_prototype.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

If the object is simple to create, call the class. If it is frozen, use `dataclasses.replace()`, which makes a changed copy in one step.

## Common mistakes

- Writing `new = old`. That is a second name for the same object, not a copy.
- Using `copy.copy()` when the object holds lists or other objects.
- Using `deepcopy` on objects that hold files, locks or connections, which cannot be copied.

## Summary

1. Copy a ready-made object, then change the copy.
2. A shallow copy shares the inner objects. A deep copy does not.
3. Keep the copying inside `clone()`.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[prototype_advanced.py](code/prototype_advanced.py) covers:

1. **Three kinds of copy** (a second name, a shallow copy and a deep copy)
2. **Not everything should be copied** (a new id, and one shared photo)
3. **A shelf of prototypes** (ready-made packages, found by name)
4. **Frozen objects** (nothing can change, so sharing is safe)

## References

- [Prototype in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/prototype/python/example)
- [`copy`](https://docs.python.org/3/library/copy.html)
- [`dataclasses.replace`](https://docs.python.org/3/library/dataclasses.html#dataclasses.replace)

---

[← Builder](../04-builder/README.md) · [All design patterns](../README.md) · [Adapter →](../06-adapter/README.md)
