# Interview Practice: Abstract Factory

Try each task in `code/` before opening the answer.

## 1. Add a hybrid family: a hybrid car with a card for both fuel and charging.

<details><summary>Expected approach</summary>

Add one class. `hand_over()` and the other kits stay as they are.

```python
class HybridKit(RentalKit):
    def make_car(self) -> Car:
        return Car("hybrid car")

    def make_card(self) -> Card:
        return Card("fuel and charging card")
```

</details>
<details><summary>Follow-up questions</summary>

- **What if someone forgets `make_card()`?** Python refuses to create the kit, because the method is abstract.

</details>

## 2. Every customer should now also get a toll tag. What changes?

<details><summary>Expected approach</summary>

Every kit, because the family has a new member. If most kits use the same tag, add `make_toll_tag()` to the parent with a default, and override it where it differs. See [abstract_factory_advanced.py](code/abstract_factory_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **What does this tell you about the pattern?** It makes new families easy and new products hard. Use it when the products rarely change.

</details>

## 3. Light and dark themes each have a button, a menu and a window. Which pattern fits, and why?

<details><summary>Expected approach</summary>

Abstract factory. The parts of one theme must match, and the theme is chosen once. `DarkTheme` and `LightTheme` each make all three parts.

</details>
<details><summary>Follow-up questions</summary>

- **What if you only needed buttons?** A simple factory is enough.

</details>

[← Back to the lesson](README.md)
