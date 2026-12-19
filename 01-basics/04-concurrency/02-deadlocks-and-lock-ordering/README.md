# Deadlocks and Lock Ordering

**Video:** [Deadlocks and Lock Ordering in Python](https://youtu.be/1BQlQoiroTs) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** Asha moves a car from Pune to Mumbai. At the same moment, Ravi moves one from Mumbai to Pune. Asha locks Pune and waits for Mumbai. Ravi locks Mumbai and waits for Pune. Neither will ever let go. There is no error, and the app simply stops.

```mermaid
sequenceDiagram
    participant A as Asha's thread
    participant P as Pune lock
    participant M as Mumbai lock
    participant R as Ravi's thread
    A->>P: lock
    R->>M: lock
    A->>M: wait for Mumbai
    R->>P: wait for Pune
    Note over A,R: both wait forever
```

## The problem

In [before_deadlocks_and_lock_ordering.py](code/before_deadlocks_and_lock_ordering.py), `move()` locks the giving branch first, and then the receiving branch. Two moves in opposite directions take the same two locks in opposite order. Each holds what the other one needs. This is a **deadlock**.

## The idea and code

**Always take several locks in the same order.** Then two threads cannot wait for each other in a circle.

```python
def move(car: str, source: Branch, target: Branch) -> None:
    if source.id == target.id:
        raise ValueError("Choose two different branches")
    first, second = sorted([source, target], key=lambda branch: branch.id)
    with first.lock, second.lock:
        source.cars.remove(car)
        target.cars.append(car)
```

- **`sorted(..., key=id)`** gives both threads the same order, whatever the direction of the move.
- **Both start with the same lock.** One gets it, and the other waits without holding anything.
- **The order must be fixed and unique.** A database id is a good key. A name that can change is not.
- **The same id twice** is refused. The same branch would wait for its own lock, and two branches with one id would have no fixed order.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_deadlocks_and_lock_ordering.py
python -m pytest tests
```

Full code: [after_deadlocks_and_lock_ordering.py](code/after_deadlocks_and_lock_ordering.py) · Practice: [interview practice](interview.md) · [Concurrency questions and answers](../qa.md)

## When not to use it

If you never hold two locks at once, you do not need an order. One lock for all the branches is simpler, and often fast enough.

## Common mistakes

- Locking in the order of the parameters, as in the story.
- Calling other code while holding a lock. It may take a second lock that you do not know about.
- Adding a timeout and nothing else. The threads stop waiting, but somebody must still try again.

## Summary

1. A deadlock is a circle of threads that wait for each other.
2. Take locks in one fixed order.
3. Better still, hold only one lock at a time.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[deadlocks_and_lock_ordering_advanced.py](code/deadlocks_and_lock_ordering_advanced.py) covers:

1. **Four conditions** (a deadlock needs all of them)
2. **Give up and try again** (with a random pause)
3. **Calls to other code** (never while holding a lock)
4. **Check the order** (an error today is better than a hang next month)
5. **Find a stuck thread** (ask Python what each thread is doing)

## References

- [`threading`: lock objects](https://docs.python.org/3/library/threading.html#lock-objects)
- [`faulthandler`](https://docs.python.org/3/library/faulthandler.html)

---

[← Race Conditions and Locks](../01-race-conditions-and-locks/README.md) · [All concurrency topics](../README.md) · [Producer-Consumer and Resource Locking →](../03-producer-consumer-and-resource-locking/README.md)
