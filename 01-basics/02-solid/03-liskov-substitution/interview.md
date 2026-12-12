# Interview Practice: Liskov Substitution

Try each task in `code/` before opening the answer.

## 1. `Car.rent(days)` accepts 1 day or more. `LuxuryCar.rent(days)` raises an error below 3 days. What is wrong, and how do you fix it?

<details><summary>Expected approach</summary>

The child asks for more than the parent. Code that rents any car for 1 day now fails for a luxury car.

Make the minimum part of the parent's promise, so that every caller knows about it.

```python
class Car:
    min_days = 1

    def rent(self, days: int) -> str:
        if days < self.min_days:
            raise ValueError(f"Rent for at least {self.min_days} days")
        return f"Rented for {days} days"


class LuxuryCar(Car):
    min_days = 3
```

</details>
<details><summary>Follow-up questions</summary>

- **The child still refuses 1 day. Why is it safe now?** The promise changed. It is now "at least `min_days`", and callers can read that value first.
- **What if the child accepted fewer days than the parent?** That is safe. A child may accept more than its parent.

</details>

## 2. In maths a square is a rectangle. Should `Square` inherit from `Rectangle`?

<details><summary>Expected approach</summary>

Not if the sides can be changed. A caller sets the width to 3 and the length to 5, and expects an area of 15. A square changes both sides together and gives 25.

Keep them as separate shapes with the same `area()` method, or make them unchangeable. The full answer is in [liskov_substitution_advanced.py](code/liskov_substitution_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Why does an unchangeable version solve it?** With no setters, there is no promise about changing one side alone.
- **Would a type checker find this?** No. The types are correct, and only the behaviour is wrong. You need a test.

</details>

## 3. You have five insurance classes with one parent. How do you test that all of them keep its promise?

<details><summary>Expected approach</summary>

Write the promise as one test, and run it on every child.

```python
@pytest.mark.parametrize("insurance", [BasicInsurance(), FullInsurance()])
def test_keeps_the_promise(insurance: Insurance) -> None:
    for days in (1, 2, 30):
        assert insurance.quote(days) >= 0
```

</details>
<details><summary>Follow-up questions</summary>

- **What does a new child need?** One more entry in the list.
- **Does each child still need its own tests?** Yes, for what is special about it, such as its price.

</details>

## 4. A read-only `Booking` list inherits from `list` and raises an error in `append`. Is that a good design?

<details><summary>Expected approach</summary>

No. Any code that accepts a `list` may call `append`, so this child breaks the promise. Keep a list inside the class and offer only reading, or return a `tuple`.

</details>
<details><summary>Follow-up questions</summary>

- **What type should a function ask for if it only reads?** `Sequence` from `collections.abc`. It does not promise `append`.
- **Which principle does that use?** Interface segregation: ask only for what you need.

</details>

[← Back to the lesson](README.md)
