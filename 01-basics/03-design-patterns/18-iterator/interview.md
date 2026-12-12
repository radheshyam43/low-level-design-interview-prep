# Interview Practice: Iterator

Try each task in `code/` before opening the answer.

## 1. Loop over the cars from cheapest to most expensive, without changing the normal order.

<details><summary>Expected approach</summary>

Add a method that gives the items in that order. `__iter__` stays the same. See [iterator_advanced.py](code/iterator_advanced.py).

```python
def by_price(self) -> Iterator[Car]:
    yield from sorted(self._cars, key=lambda car: car.price)
```

</details>
<details><summary>Follow-up questions</summary>

- **Does this copy the cars?** `sorted` makes a new list, but the cars inside are the same objects.

</details>

## 2. A website gives bookings in pages of 100. Give the caller one simple loop, and read only the pages that are needed.

<details><summary>Expected approach</summary>

Write a generator. It asks for a page, gives its items with `yield from`, and continues until a page is empty. See [iterator_advanced.py](code/iterator_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **The caller stops after 5 bookings. How many pages are read?** One. The generator waits after each item.
- **What if a page fails?** The error appears inside the caller's loop. Retry inside the generator if the request is safe to repeat.

</details>

## 3. Why does the second loop print nothing? `cars = (c for c in fleet)`, then two `for` loops over `cars`.

<details><summary>Expected approach</summary>

`cars` is a generator, and a generator can be used once. After the first loop, it is empty. Loop over `fleet` itself, or make a list.

</details>
<details><summary>Follow-up questions</summary>

- **Why does looping over `fleet` twice work?** Each loop calls `fleet.__iter__()`, which starts a new iterator.

</details>

[← Back to the lesson](README.md)
