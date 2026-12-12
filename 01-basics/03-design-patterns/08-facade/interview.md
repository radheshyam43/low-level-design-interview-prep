# Interview Practice: Facade

Try each task in `code/` before opening the answer.

## 1. Booking a car takes four steps: check the licence, find a car, take the payment, send a message. The website and the call centre both do this. Design it.

<details><summary>Expected approach</summary>

Create a `BookingDesk` with one method, `book(customer, dates)`. It receives the four parts and calls them in order. The website and the call centre both use it.

</details>
<details><summary>Follow-up questions</summary>

- **Why check the licence before the payment?** A failed check then costs nothing. Put the steps that are hard to undo last.
- **What if the message fails?** Keep the booking. Save the message and send it again later.

</details>

## 2. The payment worked, but the keys are missing. What should the facade do?

<details><summary>Expected approach</summary>

Give the money back and raise the error again. The facade knows which steps already ran. See [facade_advanced.py](code/facade_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **What if giving back the money also fails?** Store the refund as a job and retry it. Somebody must be able to see it.

</details>

## 3. What is the difference between a facade and the single responsibility principle's coordinating class?

<details><summary>Expected approach</summary>

They often look the same. "Facade" describes the purpose for the caller: one simple front door. "Coordinator" describes the job inside: running the steps in order.

</details>
<details><summary>Follow-up questions</summary>

- **Does a facade break single responsibility?** Not while it only calls the parts. It does when it starts to contain their rules.

</details>

[← Back to the lesson](README.md)
