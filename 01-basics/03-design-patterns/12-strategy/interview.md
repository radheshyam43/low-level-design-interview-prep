# Interview Practice: Strategy

Try each task in `code/` before opening the answer.

## 1. Add a plan: 300 per day, and 5 per km. What changes in `Rental`?

<details><summary>Expected approach</summary>

Nothing. Add one class.

```python
class Mixed(PricingPlan):
    def price(self, trip: Trip) -> int:
        return trip.days * 300 + trip.km * 5
```

</details>
<details><summary>Follow-up questions</summary>

- **What if each city has its own rates?** Pass the rates to `__init__`. A new rate is a new object, not a new class.

</details>

## 2. Show the customer the cheapest plan for their trip.

<details><summary>Expected approach</summary>

Every plan takes the same `Trip`, so try them all and take the lowest price. See [strategy_advanced.py](code/strategy_advanced.py).

```python
best = min(plans, key=lambda plan: plan.price(trip))
```

</details>
<details><summary>Follow-up questions</summary>

- **What if the customer changes the trip later?** Ask again with the new trip. The cheapest plan may be a different one.

</details>

## 3. What is the difference between strategy and state?

<details><summary>Expected approach</summary>

The structure is the same: an object holds another object and calls it. With strategy, the caller picks the way, and the strategies do not know each other. With state, the object moves from one state to the next by its own rules.

</details>
<details><summary>Follow-up questions</summary>

- **Give an example of each.** A pricing plan is a strategy. A booking that goes from booked to picked up to returned is a state.

</details>

[← Back to the lesson](README.md)
