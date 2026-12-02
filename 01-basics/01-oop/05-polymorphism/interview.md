# Interview Practice: Polymorphism

Try each task in `code/` before opening the answer.

## 1. Add a `LongRentSuv`: the SUV price, but 10% off for 7 days or more.

<details><summary>Expected approach</summary>

```python
class LongRentSuv(Suv):
    def rent_cost(self, days: int) -> int:
        cost = super().rent_cost(days)
        return cost * 90 // 100 if days >= 7 else cost
```

</details>
<details><summary>Follow-up questions</summary>

- **Does `cheapest` change?** No. It calls only `rent_cost`.
- **Could you avoid a subclass?** Yes. A wrapper that gives the long-rent discount to any car would also work for hatchbacks.

</details>

## 2. Any car can be booked with a driver, for 800 more a day. Where does the rule go?

<details><summary>Expected approach</summary>

Not in every car class. Write one wrapper that holds another car and has the same methods:

```python
class WithDriver(Car):
    def __init__(self, car: Car) -> None:
        super().__init__(car.model)
        self.car = car

    def rent_cost(self, days: int) -> int:
        return self.car.rent_cost(days) + days * 800

    def label(self) -> str:
        return f"{self.car.label()} + driver"
```

</details>
<details><summary>Follow-up questions</summary>

- **Which pattern is this?** Decorator.
- **Why not check in `cheapest`?** It would have to know every extra and every car's rules.

</details>

## 3. Two cars cost the same. Which one wins?

<details><summary>Expected approach</summary>

`min` returns the first one it meets, so it depends on list order. If that matters, make the rule clear, for example cost first, then the model name:

```python
min(cars, key=lambda car: (car.rent_cost(days), car.model))
```

A real business rule, such as "the newest car wins", needs that data on `Car` first, for example a `year` field.

</details>
<details><summary>Follow-up questions</summary>

- **Why test this?** Otherwise a harmless reorder of the list changes which car customers see.
- **What if a car raises an error?** Decide on purpose: skip and log it, or fail the search.

</details>

## 4. Can you do this without classes?

<details><summary>Expected approach</summary>

Yes. If a price plan is only one calculation, a function is enough:

```python
from collections.abc import Callable

PricePlan = Callable[[int], int]

def hatchback_plan(days: int) -> int:
    return days * 1000
```

Choose a class when the car has several methods or its own data.

</details>
<details><summary>Follow-up questions</summary>

- **Is this still polymorphism?** Yes. The same call runs different behaviour.
- **What do you lose?** A place for `label` and for data such as the model, unless you use a closure.

</details>

[← Back to the lesson](README.md)
