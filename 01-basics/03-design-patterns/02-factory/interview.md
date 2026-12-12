# Interview Practice: Factory

Try each task in `code/` before opening the answer.

## 1. Add a `"luxury"` car at 2000 per day. What do you edit?

<details><summary>Expected approach</summary>

Write the class, and add one line to `CARS`. `book()` and `quote()` stay as they are.

```python
class LuxuryCar(Car):
    def rent(self, days: int) -> int:
        return days * 2000


CARS["luxury"] = LuxuryCar
```

</details>
<details><summary>Follow-up questions</summary>

- **Editing the dict breaks open/closed. Is that a problem?** No. Something must list the choices, and one line in one place is cheap.
- **Can you avoid the edit?** Yes, with classes that register themselves. The advanced file shows it, and its cost.

</details>

## 2. Bookings arrive as text: `"Corolla,3"`. Where do you put the code that reads it?

<details><summary>Expected approach</summary>

In a classmethod on `Booking`, such as `Booking.from_text("Corolla,3")`. `__init__` stays simple, and the name says what the input is. See [factory_advanced.py](code/factory_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Why use `cls(...)` and not `Booking(...)`?** A child class that calls the method then gets its own type.
- **What if the text is broken?** Let it raise a `ValueError`. Do not return `None`.

</details>

## 3. What is the difference between a simple factory, a factory method and an abstract factory?

<details><summary>Expected approach</summary>

- **Simple factory:** one function chooses a class, usually by name.
- **Factory method:** the parent runs the steps and calls a method to create the object. Child classes override that method.
- **Abstract factory:** one object creates a whole set of matching objects.

</details>
<details><summary>Follow-up questions</summary>

- **Which one do you use most in Python?** The simple factory, as a function with a dict.

</details>

[← Back to the lesson](README.md)
