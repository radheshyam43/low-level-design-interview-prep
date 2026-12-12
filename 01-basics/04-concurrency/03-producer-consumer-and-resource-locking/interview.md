# Interview Practice: Producer-Consumer and Resource Locking

Try each task in `code/` before opening the answer.

## 1. On a busy day, 500 cars come back, and the queue grows without end. What do you change?

<details><summary>Expected approach</summary>

Give the queue a `maxsize`. Then decide what happens when it is full: wait, or refuse with a clear message. Also measure if more workers would help. See [producer_consumer_and_resource_locking_advanced.py](code/producer_consumer_and_resource_locking_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Why not only add more workers?** If the washing bays are the limit, more workers only wait there. Find the slowest part first.

</details>

## 2. One car has no key, and `wash()` raises an error. After that, fewer cars are washed. Why, and how do you fix it?

<details><summary>Expected approach</summary>

The error ended the worker's thread. Catch the error for each car, record it, and go on with the next one. See [producer_consumer_and_resource_locking_advanced.py](code/producer_consumer_and_resource_locking_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Should the worker try the car again?** Only for errors that may pass, such as a lost connection. Limit the number of tries, and then put the car in a list for a person to look at.

</details>

## 3. A customer chooses a car and has five minutes to pay. Others must not book it in this time. Design it.

<details><summary>Expected approach</summary>

Store a hold: the car, the customer, and the time when it ends. A short lock protects the table. `confirm()` works only for the holder, and only before the time is over. See [producer_consumer_and_resource_locking_advanced.py](code/producer_consumer_and_resource_locking_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Why not keep a `Lock` for five minutes?** All other bookings would wait, and the lock stays closed if the customer leaves.
- **The payment ends one second after the hold. What now?** Do not sell the car twice. Check the hold again after the payment, and return the money if the car is gone. Or make the hold longer than the payment can take.

</details>

## 4. Write a queue with a limit. `put()` waits when it is full, and `get()` waits when it is empty.

<details><summary>Expected approach</summary>

Use a `deque`, one lock, and two conditions: "not empty" and "not full". Each method waits for its condition, changes the deque, and wakes the other side. The full code is in [producer_consumer_and_resource_locking_advanced.py](code/producer_consumer_and_resource_locking_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Why `while` and not `if` around `wait()`?** After the wake-up, another thread may have taken the item. The test must run again. `wait_for()` does this for you.
- **Would you use this class in real code?** No. Use `queue.Queue`, which is tested and does the same.

</details>

[← Back to the lesson](README.md)
