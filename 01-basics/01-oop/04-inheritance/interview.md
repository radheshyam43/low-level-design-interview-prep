# Interview Practice: Inheritance

Try each task in `code/` before opening the answer.

## 1. Add a `HybridCar`: petrol range plus a small battery that adds a fixed number of km.

Hint: a hybrid is a kind of petrol car here, so it can be a child of `PetrolCar`.

<details><summary>Expected approach</summary>

```python
class HybridCar(PetrolCar):
    def __init__(self, brand: str, model: str, battery_km: int) -> None:
        super().__init__(brand, model)
        self.battery_km = battery_km

    def range_km(self, percent_full: int) -> int:
        return super().range_km(percent_full) + self.battery_km
```

</details>
<details><summary>Follow-up questions</summary>

- **What if you forget `super().__init__(brand, model)`?** `self.brand` is never set, so `describe` raises `AttributeError`.
- **Why call `super().range_km` here, but not in `ElectricCar`?** A hybrid builds on the petrol range. An electric car's range has nothing to do with it.

</details>

## 2. A rental car gets an engine swap: petrol to electric. Redesign it.

<details><summary>Expected approach</summary>

An object should not have to change its class, and creating a new car would lose its km and history. Give the car an engine:

```python
class Car:
    def __init__(self, brand: str, model: str, engine: Engine) -> None:
        self.brand = brand
        self.model = model
        self.engine = engine

    def range_km(self, percent_full: int) -> int:
        return percent_full * self.engine.km_per_percent
```

Swapping is now `car.engine = electric_motor`. This is composition.

</details>
<details><summary>Follow-up questions</summary>

- **When is inheritance still right?** When the type is fixed for life and "is a" holds.
- **Which pattern is close to this?** Strategy: the changing part is a separate, swappable object.

</details>

## 3. `Car` has `refuel(litres)`. An electric car cannot refuel, so someone raises an error in `ElectricCar.refuel`. What is wrong?

<details><summary>Expected approach</summary>

It breaks Liskov substitution. Code that works with any `Car` would now fail for an electric car. Move `refuel` to a class that only fuel cars inherit, such as `FuelCar`, and keep `drive` in the shared parent.

</details>
<details><summary>Follow-up questions</summary>

- **How would you notice it early?** Run the parent's tests against every child.
- **Can a child accept fewer inputs than the parent?** No. It may accept more, but not fewer.

</details>

## 4. What does this print, and why?

```python
class A:
    def who(self): return "A"

class B(A):
    def who(self): return "B" + super().who()

class C(A):
    def who(self): return "C" + super().who()

class D(B, C):
    pass

print(D().who())
```

<details><summary>Expected approach</summary>

It prints `BCA`. The method resolution order is D, B, C, A. In `B`, `super()` means the next class in that order, which is `C`, not always the parent.

</details>
<details><summary>Follow-up questions</summary>

- **How can you see the order?** `D.__mro__`.
- **What is this shape called?** The diamond problem. Python orders it with C3 linearization, so `A` runs only once.

</details>

[← Back to the lesson](README.md)
