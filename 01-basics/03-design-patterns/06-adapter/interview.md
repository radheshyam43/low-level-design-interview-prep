# Interview Practice: Adapter

Try each task in `code/` before opening the answer.

## 1. A map library has `get_route(lat1, lon1, lat2, lon2)` and returns metres. Your code wants `distance_km(start, end)` with city names. Write the adapter's plan.

<details><summary>Expected approach</summary>

The adapter holds the library and a table of city positions. It looks up both cities, calls `get_route`, and divides the metres by 1000.

```python
def distance_km(self, start: str, end: str) -> float:
    metres = self._maps.get_route(*CITIES[start], *CITIES[end])
    return metres / 1000
```

</details>
<details><summary>Follow-up questions</summary>

- **What if a city is unknown?** Raise your own clear error. Do not let a `KeyError` from inside reach the caller.
- **How do you test `checkout` or pricing code that uses it?** Pass a fake with `distance_km`. The library is tested only in the adapter's own test.

</details>

## 2. The payment library raises `CardPayError`, and your app catches it in six places. What is wrong?

<details><summary>Expected approach</summary>

The app now depends on the library. A change of library means six edits. The adapter should catch it and raise your own `PaymentFailed`, with `from error`. See [adapter_advanced.py](code/adapter_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Why `from error`?** The original error stays in the log, which helps you find the cause.

</details>

## 3. What is the difference between an adapter and a facade?

<details><summary>Expected approach</summary>

An adapter makes one thing fit an interface that already exists. A facade offers a new and simpler interface for several parts. The adapter is about fitting, and the facade is about simplicity.

</details>
<details><summary>Follow-up questions</summary>

- **And a decorator?** It keeps the same interface and adds behaviour.

</details>

[← Back to the lesson](README.md)
