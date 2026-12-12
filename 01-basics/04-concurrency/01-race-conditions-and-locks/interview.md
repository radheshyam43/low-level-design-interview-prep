# Interview Practice: Race Conditions and Locks

Try each task in `code/` before opening the answer.

## 1. Add `cancel(customer)`. Only the customer who booked the car may cancel it.

<details><summary>Expected approach</summary>

Use the same lock, because it changes the same data.

```python
def cancel(self, customer: str) -> bool:
    with self._lock:
        if self.booked_by != customer:
            return False
        self.booked_by = None
        return True
```

</details>
<details><summary>Follow-up questions</summary>

- **Why is a second lock wrong here?** Two locks do not stop each other. `book()` and `cancel()` could then change the data at the same time.

</details>

## 2. The payment takes five seconds and can fail. Nobody may wait for it, and the car must not be sold twice. Design `book()`.

<details><summary>Expected approach</summary>

Mark the car as held inside the lock. Pay without the lock. Then lock again, and mark it as booked, or as free if the payment failed. See [race_conditions_and_locks_advanced.py](code/race_conditions_and_locks_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **What if the program stops during the payment?** The car stays held. Store the time of the hold, and free it after a limit.
- **What if the payment worked, but the answer was lost?** Ask the payment company before you free the car. Send a unique key with each payment, so that a repeated request is charged only once.

</details>

## 3. How do you test that the old code has a race condition?

<details><summary>Expected approach</summary>

Do not rely on luck. Make both threads stop at the dangerous point, for example with a `threading.Barrier(2)`. Then both have done the check before either one continues. See the test file of this topic.

</details>
<details><summary>Follow-up questions</summary>

- **Why is `time.sleep()` weaker?** It only makes the bad order likely. A slow computer can still break the test.

</details>

## 4. The app now runs on three servers. Is the lock still enough?

<details><summary>Expected approach</summary>

No. Each server has its own lock. Let the database check and change in one `UPDATE ... WHERE booked_by IS NULL`, and look at the number of changed rows. See [race_conditions_and_locks_advanced.py](code/race_conditions_and_locks_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **What is the difference between pessimistic and optimistic locking?** Pessimistic: lock the row first, so that others wait. Optimistic: do not wait, but save only if the version has not changed, and try again if it has.
- **When do you prefer optimistic?** When two people rarely change the same row. With many conflicts, most tries fail, and waiting is better.

</details>

[← Back to the lesson](README.md)
