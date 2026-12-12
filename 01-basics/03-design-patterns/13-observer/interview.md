# Interview Practice: Observer

Try each task in `code/` before opening the answer.

## 1. A customer waits for a Defender. Tell them once when it is free, and then stop.

<details><summary>Expected approach</summary>

The watcher signs off as soon as it gets the news. The car must loop over a copy of its list, because the list changes during the loop. See [observer_advanced.py](code/observer_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **What goes wrong without the copy?** The loop skips the next watcher, and that customer hears nothing.
- **Two customers wait for the same car. Who gets it?** Telling both does not book it. The first one to book wins, and the booking must check again that the car is free.

</details>

## 2. The website is down, so its watcher raises an error. The watchers after it get no news. Fix it.

<details><summary>Expected approach</summary>

Catch the error for each watcher, continue with the others, and then report all errors together. Do not hide them. See [observer_advanced.py](code/observer_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **What if a watcher is slow?** Everyone waits for it. Put the event in a queue, and let a worker handle the slow part.

</details>

## 3. What is the difference between an observer and an event bus?

<details><summary>Expected approach</summary>

With observer, a watcher signs up at the object itself. With an event bus, both sides know only the bus. The bus suits many senders, but it is harder to see who reacts to an event.

</details>
<details><summary>Follow-up questions</summary>

- **Does either work between two servers?** No. They live in one process. Use a message system between servers.

</details>

[← Back to the lesson](README.md)
