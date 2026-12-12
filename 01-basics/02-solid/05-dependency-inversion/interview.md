# Interview Practice: Dependency Inversion

Try each task in `code/` before opening the answer.

## 1. Test that `book()` sends the right message, without sending anything.

<details><summary>Expected approach</summary>

Pass in a fake that remembers what it was asked to send.

```python
class FakeSender:
    def __init__(self) -> None:
        self.sent: list[tuple[str, str]] = []

    def send(self, phone: str, text: str) -> None:
        self.sent.append((phone, text))


def test_book_sends_a_message() -> None:
    sender = FakeSender()
    RentalService(sender).book("9000000001", "Corolla")
    assert sender.sent == [("9000000001", "Corolla is booked")]
```

</details>
<details><summary>Follow-up questions</summary>

- **Why not use `unittest.mock.patch`?** It works, but the test then depends on where the class is imported. A fake uses the normal constructor.
- **Does this test prove that SMS works?** No. `SmsSender` needs its own test against the real service or its test mode.

</details>

## 2. If SMS is down, the app should try WhatsApp. Do not change `RentalService`.

<details><summary>Expected approach</summary>

Write a `FallbackSender` that is also a `Sender`. It holds a list of senders and tries them in order. The service still sees one sender. The full answer is in [dependency_inversion_advanced.py](code/dependency_inversion_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Which errors should move on to the next sender?** Only connection errors. Catching everything would hide bugs.
- **What if SMS was sent, but the reply was lost?** The customer may get two messages. For a booking message that is acceptable. For a payment it is not.

</details>

## 3. A car is held for 10 minutes. Test that the hold ends, without waiting.

<details><summary>Expected approach</summary>

Time is a dependency, so pass in the clock.

```python
class CarHold:
    def __init__(self, now: Callable[[], datetime] = datetime.now) -> None:
        self._now = now
        self._ends = now() + timedelta(minutes=10)

    def is_active(self) -> bool:
        return self._now() < self._ends
```

The test passes a fake clock and moves it forward.

</details>
<details><summary>Follow-up questions</summary>

- **Why have a default?** Normal code should not have to mention the clock.
- **What else can be passed in like this?** Random numbers and generated ids.

</details>

## 4. What is the difference between dependency inversion and dependency injection?

<details><summary>Expected approach</summary>

Inversion is the goal: important code depends on an interface, not on a detail. Injection is one way to get there: the object receives what it needs from outside.

You can inject without inverting, for example by passing in a class that is tied to SMS.

</details>
<details><summary>Follow-up questions</summary>

- **Do you need a framework for injection in Python?** No. Pass the objects to the constructor, and build them in one place.
- **Who should own the interface?** The code that uses it, because it lists what that code needs.

</details>

[← Back to the lesson](README.md)
