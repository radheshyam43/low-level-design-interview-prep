# Interview Practice: Encapsulation

Try each task in `code/` before opening the answer.

## 1. Add a daily spend limit of 1000 to `Wallet`.

<details><summary>Expected approach</summary>

Keep `_spent_today` inside the wallet. Check every rule first, then change the state.

```python
DAILY_LIMIT = 1000

def pay(self, amount: int) -> None:
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if amount > self._balance:
        raise ValueError("Not enough balance")
    if self._spent_today + amount > DAILY_LIMIT:
        raise ValueError("Daily limit reached")
    self._balance -= amount
    self._spent_today += amount
```

</details>
<details><summary>Follow-up questions</summary>

- **Why check everything before changing anything?** A failed payment must leave the wallet unchanged.
- **How would you reset it each day?** Store the date of the last payment and reset when it changes. Pass the clock in, so tests can control it.

</details>

## 2. Make `pay` safe when two threads call it.

<details><summary>Expected approach</summary>

The check and the update must happen under one lock.

```python
def pay(self, amount: int) -> None:
    with self._lock:  # threading.Lock(), created in __init__
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self._balance:
            raise ValueError("Not enough balance")
        self._balance -= amount
```

`add_money` must use the same lock.

</details>
<details><summary>Follow-up questions</summary>

- **Does the GIL make this unnecessary?** No. A thread can be paused between the check and the update.
- **Does a lock help with two servers?** No. It works in one process only. Use a database transaction or an atomic update.

</details>

## 3. Add `transfer(source, target, amount)` without risking a deadlock.

<details><summary>Expected approach</summary>

Lock both wallets in a fixed order, for example by a unique `wallet_id`, whichever way the money moves. While holding both locks, check the balance and change both. Reject a transfer from a wallet to itself, because a plain `Lock` would block forever.

</details>
<details><summary>Follow-up questions</summary>

- **What goes wrong without a fixed order?** A to B and B to A can each hold one lock and wait for the other.
- **Can `transfer` call `pay` while holding the locks?** Not with a plain `Lock`, since `pay` takes it again. Use an `RLock`, or a private helper that expects the lock to be held.

</details>

## 4. Add a payment history that callers can read but not change.

<details><summary>Expected approach</summary>

Return a copy, not the internal list.

```python
@property
def history(self) -> tuple[int, ...]:
    return tuple(self._history)
```

</details>
<details><summary>Follow-up questions</summary>

- **Why is returning `self._history` unsafe?** The caller gets the real list and can clear it.
- **Is the tuple enough if it holds mutable objects?** No. Those objects can still change. Make them frozen too.

</details>

[← Back to the lesson](README.md)
