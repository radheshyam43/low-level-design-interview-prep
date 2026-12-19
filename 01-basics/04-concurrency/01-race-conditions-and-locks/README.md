# Race Conditions and Locks

**Video:** [Race Conditions and Locks in Python](https://youtu.be/D1yp6gmws5M) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** one Defender is left. Asha and Ravi press "book" at the same moment. The app checks for Asha: the car is free. It checks for Ravi: the car is still free. Both pay, and both are told "booked". There is one car.

```mermaid
sequenceDiagram
    participant A as Asha's thread
    participant C as Defender
    participant R as Ravi's thread
    A->>C: is it free?
    C-->>A: yes
    R->>C: is it free?
    C-->>R: yes
    A->>C: book for Asha
    R->>C: book for Ravi
    Note over C: two customers, one car
```

## The problem

In [before_race_conditions_and_locks.py](code/before_race_conditions_and_locks.py), `book()` first checks, and then changes. Another thread can run between these two steps. This is a **race condition**: the result depends on who is faster.

## The idea and code

**Make the check and the change one step that only one thread can do at a time.** A lock does this.

```python
class Car:
    def __init__(self) -> None:
        self.booked_by: str | None = None
        self._lock = threading.Lock()

    def book(self, customer: str) -> bool:
        with self._lock:
            if self.booked_by is not None:
                return False
            self.booked_by = customer
        take_payment()
        return True
```

- **`with self._lock`** lets one thread in. The others wait at this line.
- **The check and the change are together** inside the lock. This part is called the **critical section**.
- **`take_payment()` is outside**, because it is slow. Nobody waits for another person's payment.
- **`with` always opens the lock again**, even after an error.

If the payment fails, the car must become free again. The advanced file shows this.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_race_conditions_and_locks.py
python -m pytest tests
```

Full code: [after_race_conditions_and_locks.py](code/after_race_conditions_and_locks.py) · Practice: [interview practice](interview.md) · [Concurrency questions and answers](../qa.md)

## When not to use it

If threads share nothing, or share only data that never changes, you do not need a lock. Frozen dataclasses and tuples of fixed values are safe to share.

## Common mistakes

- Putting only the change inside the lock, and the check outside. The race is still there.
- Creating the lock inside the method. Each thread then gets its own lock.
- Locking the write in one method, and forgetting another method that writes the same data.
- Doing slow work, such as a payment, while holding the lock.

## Summary

1. A race condition needs shared data that changes.
2. Put the check and the change in one lock.
3. Keep the locked part short.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[race_conditions_and_locks_advanced.py](code/race_conditions_and_locks_advanced.py) covers:

1. **Why += is not safe** (read, add, write are three steps)
2. **Calling a locked method from a locked method** (Lock, RLock, or a private method)
3. **Hold first, then pay** (free the car if the payment fails)
4. **More than one at a time** (a semaphore counts)
5. **Two servers** (the database must decide)

## References

- [`threading`: lock objects](https://docs.python.org/3/library/threading.html#lock-objects)
- [Python glossary: global interpreter lock](https://docs.python.org/3/glossary.html#term-global-interpreter-lock)
- [`sqlite3`](https://docs.python.org/3/library/sqlite3.html)

---

[All concurrency topics](../README.md) · [Deadlocks and Lock Ordering →](../02-deadlocks-and-lock-ordering/README.md)
