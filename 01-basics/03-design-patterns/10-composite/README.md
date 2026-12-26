# Composite

**Video:** [Composite in Python](https://youtu.be/2LWupTZY_bE) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** Asha's company has regions, regions have branches, and branches have cars. She asks one question: "How many cars do we have?" The code was written for branches and cars. When regions arrive, it counts wrongly and says nothing.

```mermaid
classDiagram
    class FleetItem {
        <<abstract>>
        +car_count()*
    }
    class Car {
        +car_count()
    }
    class Group {
        +name
        +add(item)
        +car_count()
    }
    FleetItem <|-- Car
    FleetItem <|-- Group
    Group o-- FleetItem : holds many
```

## The problem

In [before_composite.py](code/before_composite.py), the counting code knows exactly two levels. A region inside the company is counted as if its branches were cars: the answer is 2, but there are 4 cars.

## The idea and code

**Treat one item and a group of items in the same way.** A group asks its members, and a member can be another group.

```python
class Car(FleetItem):
    def car_count(self) -> int:
        return 1


class Group(FleetItem):
    def car_count(self) -> int:
        return sum(item.car_count() for item in self._items)
```

- **`Car`** is a leaf: it answers for itself.
- **`Group`** is the composite: it adds up the answers of its items.
- **Any depth works.** A branch, a region and the whole company are all a `Group`.
- The caller writes `company.car_count()` and never checks what is inside.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_composite.py
python -m pytest tests
```

Full code: [after_composite.py](code/after_composite.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

Use it only for a real tree, where things contain things of the same kind. For one flat list, a list is enough.

## Common mistakes

- Checking `isinstance(item, Group)` in the caller. That is the problem this pattern removes.
- Adding a group to itself, directly or through another group. The count never ends.
- Letting one car sit in two groups, so it is counted twice.

## Summary

1. One interface for a single item and for a group.
2. A group asks its items and joins the answers.
3. It fits trees: folders, menus, companies.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[composite_advanced.py](code/composite_advanced.py) covers:

1. **Walk the tree once** (many questions, one loop)
2. **Show the tree** (the depth is passed down)
3. **No loops in the tree** (a group must never contain itself)
4. **Where does add() belong?** (in the group, or in both)

## References

- [Composite in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/composite/python/example)

---

[← Proxy](../09-proxy/README.md) · [All design patterns](../README.md) · [Bridge →](../11-bridge/README.md)
