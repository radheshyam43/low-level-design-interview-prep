# Strategy

**Video:** [Strategy in Python](https://youtu.be/oMntewoybRw) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** a customer can pay per day or per kilometre. The price is worked out twice: once for the quote, and once for the final bill. The per-km plan is added to the quote, but not to the bill. The customer is promised 600, and is charged 1500.

```mermaid
classDiagram
    class Rental {
        -_plan
        +change_plan(plan)
        +quote(trip)
        +bill(trip)
    }
    class PricingPlan {
        <<abstract>>
        +price(trip)*
    }
    Rental o-- PricingPlan
    PricingPlan <|-- PerDay
    PricingPlan <|-- PerKm
```

## The problem

In [before_strategy.py](code/before_strategy.py), `quote()` and `bill()` each choose the plan with their own `if`. The new plan was added to only one of them, so the two prices differ.

## The idea and code

**Put each way of doing a job in its own class, and let the object hold the one it should use.**

```python
class PricingPlan(ABC):
    @abstractmethod
    def price(self, trip: Trip) -> int: ...


class PerKm(PricingPlan):
    def price(self, trip: Trip) -> int:
        return trip.km * 12


class Rental:
    def __init__(self, plan: PricingPlan) -> None:
        self._plan = plan
```

- **`PricingPlan`** is the strategy interface: one method, `price()`.
- **`PerDay`** and **`PerKm`** are two strategies. Each one is easy to test alone.
- **`Rental`** asks its plan. The quote and the bill cannot differ, because both use the same plan.
- The customer can switch plans, because the plan is only a field.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_strategy.py
python -m pytest tests
```

Full code: [after_strategy.py](code/after_strategy.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

With two short rules that never change, an `if` in one place is fine. In Python, a plain function is often enough as a strategy.

## Common mistakes

- Letting `Rental` check which plan it has. Then the `if` chain is back.
- Giving each strategy a different method or different parameters.
- Creating a class for a rule that is only one line. Pass a function instead.

## Summary

1. One class, or function, for each way of doing the job.
2. The object holds one and calls it.
3. Swap the strategy without changing the object.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[strategy_advanced.py](code/strategy_advanced.py) covers:

1. **Functions as strategies** (no classes needed for a single method)
2. **Strategies with settings** (one rule, different numbers)
3. **Choose the best one** (compare all the strategies)
4. **Strategy and its neighbours** (state, template method and bridge)

## References

- [Strategy in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/strategy/python/example)
- [Sorting techniques: key functions](https://docs.python.org/3/howto/sorting.html#key-functions)

---

[← Bridge](../11-bridge/README.md) · [All design patterns](../README.md) · [Observer →](../13-observer/README.md)
