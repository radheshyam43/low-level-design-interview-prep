# Interview Practice: Class and Object

Try each task in `code/` before opening the answer.

## 1. Keep a trip log: `drive()` records each trip, and `longest_trip()` returns the longest. What if the car was never driven?

<details><summary>Expected approach</summary>

Create the list in `__init__`, append in `drive`, and decide what an empty log means. Here it returns 0, because "no trips yet" is a normal state, not a mistake.

```python
def __init__(self, brand: str, model: str) -> None:
    self.brand = brand
    self.model = model
    self.km = 0
    self.trips: list[int] = []

def drive(self, km: int) -> None:
    self.km += km
    self.trips.append(km)

def longest_trip(self) -> int:
    return max(self.trips, default=0)
```

</details>
<details><summary>Follow-up questions</summary>

- **Do you need both `km` and `trips`?** No. `km` could be `sum(self.trips)`. One source of truth means the two can never disagree.
- **When would you raise an error instead of returning 0?** When an empty result is really a caller's mistake, for example asking for the average trip of a car with no trips.

</details>

## 2. Replace the `brand` and `model` strings with a small class.

<details><summary>Expected approach</summary>

A frozen dataclass names the fields and stops accidental changes.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class CarModel:
    brand: str
    name: str
```

`Car.__init__` takes a `CarModel`, so `Car(CarModel("Toyota", "Corolla"))`. Many cars can share one `CarModel`.

</details>
<details><summary>Follow-up questions</summary>

- **What does `@dataclass` generate here?** `__init__`, `__repr__`, `__eq__`, and because it is frozen, `__hash__`.
- **Is `CarModel` a class or an object?** It is a class. `CarModel("Toyota", "Corolla")` is an object of it, and many `Car` objects can point to that one object.

</details>

## 3. This code has a bug. Find it: `class Car: trips = []`

<details><summary>Expected approach</summary>

`trips` belongs to the class, so every car shares one list: Asha's trip appears in Ravi's car. Create it per object, inside `__init__`:

```python
def __init__(self, brand: str, model: str) -> None:
    self.brand = brand
    self.model = model
    self.trips = []
```

</details>
<details><summary>Follow-up questions</summary>

- **When is a class attribute correct?** For a value that all objects share, such as `WHEELS = 4`.
- **Is `def __init__(self, trips=[])` safe?** No. The default list is created once and shared between calls. Use `None` and create a new list inside.

</details>

## 4. Print a car as `Car(Toyota Corolla, 150 km)`.

<details><summary>Expected approach</summary>

Define `__repr__`:

```python
def __repr__(self) -> str:
    return f"Car({self.brand} {self.model}, {self.km} km)"
```

</details>
<details><summary>Follow-up questions</summary>

- **`__repr__` or `__str__`?** `__repr__` is for developers, `__str__` for users. `print` uses `__str__`, and falls back to `__repr__`.
- **Should two Toyota Corollas with the same km be equal?** No. Each is a different real car, so compare by something unique, such as the VIN (the number stamped on every car).

</details>

[← Back to the lesson](README.md)
