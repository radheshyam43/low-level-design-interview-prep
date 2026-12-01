# Interview Practice: Composition and UML

Try each task in `code/` before opening the answer.

## 1. Some partners carry an insulated bag, which allows ice cream. Add it.

<details><summary>Expected approach</summary>

Do not create `BikeRiderWithBag`. Give the partner an optional part:

```python
def __init__(self, name: str, vehicle: Vehicle, bag: Bag | None = None) -> None:
    self.name = name
    self.vehicle = vehicle
    self.bag = bag

def can_carry_ice_cream(self) -> bool:
    return self.bag is not None and self.bag.insulated
```

</details>
<details><summary>Follow-up questions</summary>

- **How many subclasses would inheritance need?** With 3 vehicles and 2 bag choices, up to 6, and it multiplies with every new option.
- **How can you avoid the `None` check?** Use a `NoBag` object. This is the Null Object pattern.

</details>

## 2. Draw the relationship: an order and its delivery address.

<details><summary>Expected approach</summary>

If the order stores its own copy of the address, it is composition (`Order *-- Address`). If it points to the customer's saved address, it is association.

A copy is safer here: if the customer moves later, old orders must keep the old address.

</details>
<details><summary>Follow-up questions</summary>

- **What is this copy called?** A snapshot.
- **Should `Address` be frozen?** Yes. It is a value, so replace it instead of changing it.

</details>

## 3. This line is in three places: `order.partner.vehicle.minutes_per_km`. Improve it.

<details><summary>Expected approach</summary>

Ask the nearest object to do the work:

```python
class Order:
    def delivery_time(self, km: int) -> int:
        return self.partner.delivery_time(km)
```

Callers no longer know that partners have vehicles.

</details>
<details><summary>Follow-up questions</summary>

- **Which rule is this?** The Law of Demeter: talk to your direct parts.
- **Can it be overdone?** Yes. Too many methods that only forward calls are noise.

</details>

## 4. Draw a class diagram: restaurant, menu, dish, order.

<details><summary>Expected approach</summary>

```mermaid
classDiagram
    Restaurant *-- Menu
    Menu *-- "many" Dish
    Order --> Restaurant
    Order *-- "1..*" OrderLine
    OrderLine --> Dish
```

`OrderLine` stores the quantity and the price at order time, so later menu changes do not alter old bills.

</details>
<details><summary>Follow-up questions</summary>

- **Why not link `Order` directly to `Dish`?** Quantity and price belong to this order, not to the dish.
- **What does `1..*` mean?** One or more.

</details>

[← Back to the lesson](README.md)
