# Interview Practice: Deadlocks and Lock Ordering

Try each task in `code/` before opening the answer.

## 1. Move money between two wallets. Two transfers can run in opposite directions. Write `transfer()`.

<details><summary>Expected approach</summary>

Take the two locks in the order of the wallet ids. Then check the balance, and change both.

```python
first, second = sorted([source, target], key=lambda wallet: wallet.id)
with first.lock, second.lock:
    if source.balance < amount:
        return False
    source.balance -= amount
    target.balance += amount
    return True
```

</details>
<details><summary>Follow-up questions</summary>

- **Why is the balance checked inside the locks?** Another transfer could take the money between the check and the change.
- **What if both wallets are the same?** Refuse it, or return early. A normal `Lock` would wait for itself.

</details>

## 2. The app hangs about once a week. There is no error in the log. How do you find the cause?

<details><summary>Expected approach</summary>

Ask for the stack of every thread while it hangs, with `faulthandler` or `py-spy`. If two threads wait for locks that the other one holds, it is a deadlock. Then fix the order, and add a check so it cannot come back. See [deadlocks_and_lock_ordering_advanced.py](code/deadlocks_and_lock_ordering_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **How is it different from an endless loop?** In a deadlock, the processor is idle. In an endless loop, it is busy.

</details>

## 3. A car tells its listeners about a change while it holds its lock. Why is this dangerous?

<details><summary>Expected approach</summary>

The listener is code that you do not control. It may ask the car for something, and then it waits for the same lock. It may also take other locks, in another order. Change the data inside the lock, and call the listeners after it. See [deadlocks_and_lock_ordering_advanced.py](code/deadlocks_and_lock_ordering_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Would an `RLock` fix it?** Only when the listener runs in the same thread and needs only that lock. It does not help with a second lock.
- **What changes when you call them outside the lock?** The car may have changed again by then. Pass the facts to the listener, so that it does not have to ask.

</details>

## 4. What is the difference between a deadlock, a livelock and starvation?

<details><summary>Expected approach</summary>

- **Deadlock:** the threads wait for each other, and nothing moves.
- **Livelock:** the threads are busy, but keep giving way to each other.
- **Starvation:** one thread never gets its turn, because others are always first.

</details>
<details><summary>Follow-up questions</summary>

- **How do you avoid a livelock?** Wait a random time before each new try.

</details>

[← Back to the lesson](README.md)
