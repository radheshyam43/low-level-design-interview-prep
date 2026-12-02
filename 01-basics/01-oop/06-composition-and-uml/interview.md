# Interview Practice: Composition and UML

Try each task in `code/` before opening the answer.

## 1. Some rental cars come with a child seat, which allows infants. Add it.

<details><summary>Expected approach</summary>

Do not create `CarWithChildSeat`. Give the car an optional part:

```python
def __init__(self, model: str, engine: Engine, child_seat: ChildSeat | None = None) -> None:
    self.model = model
    self.engine = engine
    self.child_seat = child_seat

def can_take_infant(self) -> bool:
    return self.child_seat is not None and self.child_seat.for_infants
```

</details>
<details><summary>Follow-up questions</summary>

- **How many subclasses would inheritance need?** With 3 engines and 2 seat choices, up to 6, and it multiplies with every new option.
- **How can you avoid the `None` check?** Use a `NoChildSeat` object. This is the Null Object pattern.

</details>

## 2. Draw the relationship: a booking and the car's daily rate.

<details><summary>Expected approach</summary>

If the booking stores its own copy of the rate, it is composition (`Booking *-- Rate`). If it points to the car's current rate, it is association.

A copy is safer here: if the rate goes up next month, old bookings must keep the old price.

</details>
<details><summary>Follow-up questions</summary>

- **What is this copy called?** A snapshot.
- **Should `Rate` be frozen?** Yes. It is a value, so replace it instead of changing it.

</details>

## 3. This line is in three places: `rental.car.engine.km_per_percent`. Improve it.

<details><summary>Expected approach</summary>

Ask the nearest object to do the work:

```python
class Rental:
    def range_km(self, percent_full: int) -> int:
        return self.car.range_km(percent_full)
```

Callers no longer know that cars have engines.

</details>
<details><summary>Follow-up questions</summary>

- **Which rule is this?** The Law of Demeter: talk to your direct parts.
- **Can it be overdone?** Yes. Too many methods that only forward calls are noise.

</details>

## 4. Draw a class diagram: rental company, branch, car, customer, booking.

<details><summary>Expected approach</summary>

```mermaid
classDiagram
    Company *-- "1..*" Branch
    Branch o-- "many" Car
    Booking --> Customer
    Booking --> Car
    Booking *-- PriceQuote
```

`PriceQuote` stores the daily rate and the number of days at booking time, so later rate changes do not alter old bookings. A car can move between branches, so a branch does not own it.

</details>
<details><summary>Follow-up questions</summary>

- **Why not put the price on `Car`?** The car's rate changes over time; the booking's price must not.
- **What does `1..*` mean?** One or more.

</details>

[← Back to the lesson](README.md)
