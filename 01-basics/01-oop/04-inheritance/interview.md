# Interview Practice: Inheritance

Try each task in `code/` before opening the answer.

## 1. Add an `ElectricRider` that takes 2 minutes per km and has a battery level.

<details><summary>Expected approach</summary>

```python
class ElectricRider(DeliveryPartner):
    def __init__(self, name: str, battery: int) -> None:
        super().__init__(name)
        self.battery = battery

    def delivery_time(self, km: int) -> int:
        return km * 2
```

</details>
<details><summary>Follow-up questions</summary>

- **What if you forget `super().__init__(name)`?** `self.name` is never set, so `login` raises `AttributeError`.
- **Why not call `super().delivery_time` here?** The new time is not based on the parent's.

</details>

## 2. A rider switches from a cycle to a bike mid-shift. Redesign it.

<details><summary>Expected approach</summary>

An object should not have to change its class. Give the rider a vehicle:

```python
class DeliveryPartner:
    def __init__(self, name: str, vehicle: Vehicle) -> None:
        self.name = name
        self.vehicle = vehicle

    def delivery_time(self, km: int) -> int:
        return km * self.vehicle.minutes_per_km
```

Switching is now `rider.vehicle = bike`. This is composition.

</details>
<details><summary>Follow-up questions</summary>

- **When is inheritance still right?** When the type is fixed for life and "is a" holds.
- **Which pattern is close to this?** Strategy: the changing part is a separate, swappable object.

</details>

## 3. A `DroneRider` cannot log in with a phone, so someone raises an error in `login`. What is wrong?

<details><summary>Expected approach</summary>

It breaks Liskov substitution. Code that works with any `DeliveryPartner` would now fail for a drone. Move `login` to a class that only human partners inherit, such as `HumanPartner`, and keep `delivery_time` in the shared parent.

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
