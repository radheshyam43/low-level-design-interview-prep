# Interview Practice: State

Try each task in `code/` before opening the answer.

## 1. Add a "paused" state: a picked up rental can be paused and continued, but not given back while it is paused.

<details><summary>Expected approach</summary>

Add one class, and one action on the base class that refuses by default.

```python
class Paused(BookingState):
    name = "paused"

    def resume(self) -> BookingState:
        return PickedUp()
```

`PickedUp` gets `pause()`, which returns `Paused()`. `Booking` passes both new actions on.

</details>
<details><summary>Follow-up questions</summary>

- **How is giving back refused?** `Paused` does not write `give_back()`, so the default in the base class raises the error.

</details>

## 2. When would you use a table of allowed moves, and not classes?

<details><summary>Expected approach</summary>

When the states differ only in which moves are allowed. Use classes when the states also do different work, such as another refund rule in each one. See [state_advanced.py](code/state_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Can you start with a table and change later?** Yes. Callers use `booking.cancel()` in both designs, so they do not notice.

</details>

## 3. A vending machine: insert a coin, choose an item, take it. Which states do you need?

<details><summary>Expected approach</summary>

`WaitingForCoin`, `HasCoin` and `GivingItem`. Choosing an item is allowed only in `HasCoin`. The machine returns to `WaitingForCoin` after the item is taken.

</details>
<details><summary>Follow-up questions</summary>

- **What if the item is sold out?** Stay in `HasCoin`, so the customer can choose another item or take the coin back.

</details>

## 4. A customer cancels while the desk hands over the keys. How do you stop both from working?

<details><summary>Expected approach</summary>

Check and change the state in one step: under a lock in one process, or with `WHERE status = 'booked'` in a database update. Only the first one succeeds.

</details>
<details><summary>Follow-up questions</summary>

- **Why is a lock not enough with two servers?** Each server has its own lock. The database is the place that both share.

</details>

[← Back to the lesson](README.md)
