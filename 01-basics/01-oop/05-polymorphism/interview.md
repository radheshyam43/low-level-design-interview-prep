# Interview Practice: Polymorphism

Try each task in `code/` before opening the answer.

## 1. Add a `CappedPercentOffer`: 20% off, but at most 60.

<details><summary>Expected approach</summary>

```python
class CappedPercentOffer(PercentOffer):
    def __init__(self, percent: int, cap: int) -> None:
        super().__init__(percent)
        self.cap = cap

    def discount(self, total: int) -> int:
        return min(super().discount(total), self.cap)
```

</details>
<details><summary>Follow-up questions</summary>

- **Does `best_offer` change?** No. It calls only `discount`.
- **Could you avoid a subclass?** Yes. A wrapper that caps any offer would also work for flat offers.

</details>

## 2. An offer should be valid only above 200. Where does the rule go?

<details><summary>Expected approach</summary>

In the offer itself: return 0 when the total is too low. If many offers need it, write one wrapper that holds another offer:

```python
class MinimumTotal(Offer):
    def __init__(self, offer: Offer, minimum: int) -> None:
        self.offer = offer
        self.minimum = minimum

    def discount(self, total: int) -> int:
        return self.offer.discount(total) if total >= self.minimum else 0

    def message(self) -> str:
        return f"{self.offer.message()} above {self.minimum}"
```

</details>
<details><summary>Follow-up questions</summary>

- **Which pattern is this?** Decorator.
- **Why not check in `best_offer`?** It would have to know every offer's rules.

</details>

## 3. Two offers give the same discount. Which one wins?

<details><summary>Expected approach</summary>

`max` returns the first one it meets, so it depends on list order. If that matters, make the rule clear, for example with a priority:

```python
max(offers, key=lambda offer: (offer.discount(total), offer.priority))
```

</details>
<details><summary>Follow-up questions</summary>

- **Why test this?** Otherwise a harmless reorder of the list changes which offer customers see.
- **What if an offer raises an error?** Decide on purpose: skip and log it, or fail the checkout.

</details>

## 4. Can you do this without classes?

<details><summary>Expected approach</summary>

Yes. If an offer is only one calculation, a function is enough:

```python
from collections.abc import Callable

Offer = Callable[[int], int]

def flat_50(total: int) -> int:
    return min(50, total)
```

Choose a class when the offer has several methods or its own data.

</details>
<details><summary>Follow-up questions</summary>

- **Is this still polymorphism?** Yes. The same call runs different behaviour.
- **What do you lose?** A place for `message` and for settings such as the amount, unless you use a closure.

</details>

[← Back to the lesson](README.md)
