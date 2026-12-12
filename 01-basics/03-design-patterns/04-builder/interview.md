# Interview Practice: Builder

Try each task in `code/` before opening the answer.

## 1. Add insurance with three levels: basic, standard and full. A driver can only be booked with full insurance. Where does the rule go?

<details><summary>Expected approach</summary>

Add a step `with_insurance(level)`, using an `Enum` for the levels. Put the rule in `build()`, not in the step, because the steps can come in any order.

```python
def build(self) -> Booking:
    if self._driver and self._insurance is not Insurance.FULL:
        raise ValueError("A driver needs full insurance")
    ...
```

</details>
<details><summary>Follow-up questions</summary>

- **Why not check in `with_driver()`?** The insurance step may come later, so the check would fail too early.

</details>

## 2. Can you get the same safety without a builder?

<details><summary>Expected approach</summary>

Often, yes. Use a frozen dataclass with `kw_only=True`, and check the rules in `__post_init__`. The first section of [builder_advanced.py](code/builder_advanced.py) shows it.

</details>
<details><summary>Follow-up questions</summary>

- **When is the builder still better?** When the parts are collected over several steps or screens, so the object is unfinished for a while.

</details>

## 3. Two bookings are made from one half-filled builder, and the second one has extras from the first. Why?

<details><summary>Expected approach</summary>

Both use the same builder, and each step changes it. Make a new builder for each booking, or let each step return a new builder. See [builder_advanced.py](code/builder_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Is the first booking changed as well?** Not if `Booking` is frozen and `build()` copied the values. If it kept the builder's list, yes.

</details>

[← Back to the lesson](README.md)
