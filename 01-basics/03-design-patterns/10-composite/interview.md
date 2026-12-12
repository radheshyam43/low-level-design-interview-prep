# Interview Practice: Composite

Try each task in `code/` before opening the answer.

## 1. Asha also wants the total value of the cars in any branch, region or the whole company. Add it.

<details><summary>Expected approach</summary>

Add `value()` to both classes. A car returns its own value. A group returns the sum of its items.

```python
class Group(FleetItem):
    def value(self) -> int:
        return sum(item.value() for item in self._items)
```

</details>
<details><summary>Follow-up questions</summary>

- **Ten more questions are coming. Do you add ten methods?** No. Add one method that walks over all cars, and answer each question outside with `sum` or `max`. See [composite_advanced.py](code/composite_advanced.py).

</details>

## 2. Design files and folders. A folder can hold files and other folders, and both have a size.

<details><summary>Expected approach</summary>

A `File` returns its own size. A `Folder` returns the sum of its items. Both share one interface with `size()`.

</details>
<details><summary>Follow-up questions</summary>

- **What if a folder is added to itself?** `size()` would never end. Before adding, walk up through the parents and refuse if you meet the same folder.
- **Sizes are asked very often, and the tree is large. What now?** Keep the total in each folder, and update the parents when a file changes. It is faster to read, and harder to keep correct.

</details>

## 3. Should `Car` have an `add()` method that raises an error, so it looks the same as `Group`?

<details><summary>Expected approach</summary>

No. It promises something a car cannot do, which breaks Liskov substitution. Keep `add()` in `Group`. The code that builds the tree knows that it has a group.

</details>
<details><summary>Follow-up questions</summary>

- **What do a car and a group share, then?** Only what both can really do, such as `car_count()`.

</details>

[← Back to the lesson](README.md)
