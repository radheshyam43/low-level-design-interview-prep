# Interview Practice: Prototype

Try each task in `code/` before opening the answer.

## 1. What does this print, and why? `b = copy(a)`, then `b.extras.append("gps")`, then `print(a.extras)`.

<details><summary>Expected approach</summary>

It shows `"gps"` in `a.extras` too. `copy` makes a new outer object, but both hold the same list. Use `deepcopy`, or copy the list yourself.

</details>
<details><summary>Follow-up questions</summary>

- **What if the code says `b.extras = ["gps"]`?** Then `a` does not change. This gives `b` a new list, and does not touch the old one.

</details>

## 2. Each booking has an `id`. Add "book again", which copies an old booking.

<details><summary>Expected approach</summary>

Write a `clone()` that copies the fields and takes a new `id`. A plain `deepcopy` would copy the old `id` too. See [prototype_advanced.py](code/prototype_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **What else should not be copied?** The payment, the status and the dates. A repeated booking starts fresh.

</details>

## 3. The admin page lets staff save their own packages and use them later. Which design fits?

<details><summary>Expected approach</summary>

Keep a dict of prototypes by name. Return a copy from `get()`, and store a copy in `add()`. No new class is needed for a new package.

</details>
<details><summary>Follow-up questions</summary>

- **Why not a factory?** A factory needs code for each kind. Here the kinds are data that staff create while the app runs.

</details>

[← Back to the lesson](README.md)
