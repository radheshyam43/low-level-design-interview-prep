# Interview Practice: Proxy

Try each task in `code/` before opening the answer.

## 1. Only managers may sell a car from the fleet. `Fleet` is used everywhere, and you do not want permission rules inside it. What do you do?

<details><summary>Expected approach</summary>

Write a `GuardedFleet` with the same methods. It checks the staff member's role, and then calls the real fleet. See [proxy_advanced.py](code/proxy_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **How can this protection fail?** If some code still receives the real `Fleet`. Give out only the guarded one.
- **Is hiding the button on the page enough?** No. The check must run on the server, because anyone can send the request.

</details>

## 2. A fuel price service is slow, and prices change once a day. Add a cache without changing the service or its callers.

<details><summary>Expected approach</summary>

Write a proxy with the same `today(city)` method. It keeps each price with the time it was read, and asks again when it is too old.

</details>
<details><summary>Follow-up questions</summary>

- **What goes wrong if the cache never ends?** Customers see old prices forever.
- **Many threads ask for the same city at once. What happens?** All of them may call the slow service. Use a lock, so that one thread asks and the others wait.

</details>

## 3. What is the difference between a proxy and a decorator?

<details><summary>Expected approach</summary>

The code looks almost the same: both wrap an object and keep its interface. The purpose differs. A proxy controls access to the object: when, who or how often. A decorator adds behaviour, and is made to be stacked.

</details>
<details><summary>Follow-up questions</summary>

- **Who creates the real object?** A proxy often creates or manages it itself. A decorator receives it from outside.

</details>

[← Back to the lesson](README.md)
