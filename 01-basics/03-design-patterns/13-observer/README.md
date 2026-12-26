# Observer

**Video:** [Observer in Python](https://youtu.be/r0Blnw8MNto) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** when a car comes back, the office screen shows it as free. Then the company adds a website. The car must tell the website too, but nobody edits the car's code. The website shows the car as rented for days, and customers go elsewhere.

```mermaid
classDiagram
    class Car {
        -_watchers
        +watch(watcher)
        +stop_watching(watcher)
        +give_back()
    }
    class Watcher {
        <<protocol>>
        +car_is_free(model)
    }
    Car o-- Watcher : tells all
    Watcher <|.. OfficeScreen
    Watcher <|.. Website
```

## The problem

In [before_observer.py](code/before_observer.py), `Car` receives the office screen and calls it directly. Every new place that needs the news means editing `Car`, and the website was forgotten.

## The idea and code

**Let others sign up for news. When something happens, tell everyone on the list.**

```python
class Car:
    def __init__(self, model: str) -> None:
        self.model = model
        self._watchers: list[Watcher] = []

    def watch(self, watcher: Watcher) -> None:
        self._watchers.append(watcher)

    def give_back(self) -> None:
        for watcher in self._watchers:
            watcher.car_is_free(self.model)
```

- **`Car`** is the subject. It keeps a list, and does not know who is on it.
- **`Watcher`** is the observer interface: one method, called when there is news.
- **`OfficeScreen`** and **`Website`** react in their own way.
- A new watcher signs up with `watch()`. `Car` stays the same.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_observer.py
python -m pytest tests
```

Full code: [after_observer.py](code/after_observer.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

If exactly one thing must happen next, and always will, call it directly. It is easier to follow.

## Common mistakes

- Never signing off. The car keeps old watchers alive and keeps calling them.
- Letting one broken watcher stop the news for the others.
- Depending on the order of the watchers.

## Summary

1. Watchers sign up.
2. The subject tells everyone on its list.
3. The subject does not know what they do.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[observer_advanced.py](code/observer_advanced.py) covers:

1. **Functions, and signing off** (watch() returns a way to stop)
2. **One broken watcher** (the others must still get the news)
3. **Forgotten watchers** (weak references let objects go)
4. **An event bus** (senders and watchers do not know each other)

## References

- [Observer in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/observer/python/example)
- [`weakref`](https://docs.python.org/3/library/weakref.html)

---

[← Strategy](../12-strategy/README.md) · [All design patterns](../README.md) · [State →](../14-state/README.md)
