# Interview Practice: Open/Closed

Try each task in `code/` before opening the answer.

## 1. Add a festival offer: 20% off, but never more than 500.

<details><summary>Expected approach</summary>

Add one class. `PriceCalculator` and the other discounts stay as they are.

```python
class FestivalDiscount(Discount):
    def amount(self, rent: int) -> int:
        return min(rent * 20 // 100, 500)
```

</details>
<details><summary>Follow-up questions</summary>

- **What if the limit changes every festival?** Pass it to `__init__`, so a new limit is a new object, not a new class.
- **Which tests do you run?** A new test for this class. The old tests should pass without edits.

</details>

## 2. A customer has two offers. Use the better one, without changing `PriceCalculator`.

<details><summary>Expected approach</summary>

"The best of these" is also a discount, so make it one.

```python
class BestDiscount(Discount):
    def __init__(self, discounts: list[Discount]) -> None:
        self._discounts = discounts

    def amount(self, rent: int) -> int:
        return max((d.amount(rent) for d in self._discounts), default=0)
```

[open_closed_advanced.py](code/open_closed_advanced.py) also adds offers together.

</details>
<details><summary>Follow-up questions</summary>

- **Why `default=0`?** With no discounts, `max` would raise an error.
- **What is risky about adding offers together?** Together they can be worth more than the rent, so limit the sum.

</details>

## 3. The website sends the discount as text, such as `"weekend"`. Where does the choice go?

<details><summary>Expected approach</summary>

In one dict, at the edge of the app, where the request arrives.

```python
DISCOUNTS: dict[str, Discount] = {
    "weekend": WeekendDiscount(),
    "student": StudentDiscount(),
}
```

An unknown name must raise an error, not give the full price quietly.

</details>
<details><summary>Follow-up questions</summary>

- **You must edit the dict for each new offer. Does that break the principle?** Something has to list the choices. One line in one place is fine. The pricing code stays closed.
- **How can a discount add itself to the dict?** Use a decorator that registers it. Its file must still be imported.

</details>

## 4. Your teammate wants an interface for tax, although the tax rule has never changed. What do you say?

<details><summary>Expected approach</summary>

Keep the plain function. An interface with one class adds reading work and no benefit today. Add it when a second tax rule arrives, because then you know what really differs.

</details>
<details><summary>Follow-up questions</summary>

- **When would you add it now?** When the second rule is already planned, such as a launch in another country.
- **What makes adding it later easy?** Keeping the tax rule in one function, and having tests for it.

</details>

[← Back to the lesson](README.md)
