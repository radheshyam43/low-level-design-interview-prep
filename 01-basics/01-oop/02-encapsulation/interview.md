# Interview Practice: Encapsulation

Try each task in `code/` before opening the answer.

## 1. Add a 40-litre fuel tank. The car does 10 km per litre. `refuel` must not overfill, and `drive` must fail if there is not enough fuel.

<details><summary>Expected approach</summary>

Keep `_fuel` inside the car. Check every rule first, then change the state.

```python
TANK_LITRES = 40
KM_PER_LITRE = 10

def refuel(self, litres: float) -> None:
    if litres <= 0:
        raise ValueError("litres must be positive")
    if self._fuel + litres > TANK_LITRES:
        raise ValueError("Tank would overflow")
    self._fuel += litres

def drive(self, km: int) -> None:
    if km <= 0:
        raise ValueError("km must be positive")
    needed = km / KM_PER_LITRE
    if needed > self._fuel:
        raise ValueError("Not enough fuel")
    self._fuel -= needed
    self._km += km
    self._trip_km += km
```

</details>
<details><summary>Follow-up questions</summary>

- **Why check everything before changing anything?** A failed drive must leave the car unchanged: no km added, no fuel used.
- **Should `fuel` have a setter?** No. A read-only `fuel` property is enough. Fuel changes only by driving or refuelling.

</details>

## 2. Make `drive` safe when two threads update the same car.

<details><summary>Expected approach</summary>

`self._km += km` reads, adds and writes. Two threads can read the same old value, and one trip is lost. The check and the update must happen under one lock.

```python
def drive(self, km: int) -> None:
    with self._lock:  # threading.Lock(), created in __init__
        if km <= 0:
            raise ValueError("km must be positive")
        self._km += km
        self._trip_km += km
```

`reset_trip` must use the same lock.

</details>
<details><summary>Follow-up questions</summary>

- **Does the GIL make this unnecessary?** No. A thread can be paused between reading and writing.
- **Does a lock help with two servers?** No. It works in one process only. Use a database transaction or an atomic update.

</details>

## 3. Each driver has a prepaid fuel card. Add `transfer(source, target, amount)` without risking a deadlock.

<details><summary>Expected approach</summary>

Lock both cards in a fixed order, for example by a unique `card_id`, whichever way the money moves. While holding both locks, check the balance and change both. Reject a transfer from a card to itself, because a plain `Lock` would block forever. The full answer is in [encapsulation_advanced.py](code/encapsulation_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **What goes wrong without a fixed order?** A to B and B to A can each hold one lock and wait for the other.
- **Can `transfer` call `pay` while holding the locks?** Not with a plain `Lock`, since `pay` takes it again. Use an `RLock`, or a private helper that expects the lock to be held.

</details>

## 4. Add a trip history that callers can read but not change.

<details><summary>Expected approach</summary>

Return a copy, not the internal list.

```python
@property
def trips(self) -> tuple[int, ...]:
    return tuple(self._trips)
```

</details>
<details><summary>Follow-up questions</summary>

- **Why is returning `self._trips` unsafe?** The caller gets the real list and can clear it, which hides how far the car was driven.
- **Is the tuple enough if it holds mutable objects?** No. Those objects can still change. Make them frozen too.

</details>

[← Back to the lesson](README.md)
