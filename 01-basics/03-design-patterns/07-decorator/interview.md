# Interview Practice: Decorator

Try each task in `code/` before opening the answer.

## 1. Add a roof box for 300. How many classes do you write?

<details><summary>Expected approach</summary>

One.

```python
class RoofBox(Extra):
    def cost(self) -> int:
        return self._rental.cost() + 300

    def label(self) -> str:
        return f"{self._rental.label()} + roof box"
```

</details>
<details><summary>Follow-up questions</summary>

- **How many classes would the "one class per mix" design need for three extras?** Eight, counting the rental with no extras. Each new extra doubles the number.

</details>

## 2. Add a 10% discount as a layer. Does it matter where you put it?

<details><summary>Expected approach</summary>

Yes. On the outside, it also covers the extras. On the inside, it covers only the car. Ask which one the company wants, and build the layers in one function so the order is fixed. See [decorator_advanced.py](code/decorator_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Is the discount an `Extra`?** It can be, because it wraps a rental and has the same interface. A name such as `RentalLayer` would fit both.

</details>

## 3. Write a Python `@retry(times=3)` for a function that checks if a car is free. What do you have to be careful about?

<details><summary>Expected approach</summary>

Retry only connection errors, raise the last error, and use `@wraps`. Retry only work that is safe to repeat. The full code is in [decorator_advanced.py](code/decorator_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Would you use it on a payment?** Not as it is. The payment may have worked, and only the answer was lost. Send a unique key with it, so the payment company can ignore the second one.
- **What else do real retries need?** A wait between tries that grows, so a busy service is not hit again at once.

</details>

[← Back to the lesson](README.md)
