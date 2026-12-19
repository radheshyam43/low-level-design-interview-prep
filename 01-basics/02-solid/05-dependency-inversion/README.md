# Dependency Inversion

**Video:** [Dependency Inversion in Python](https://youtu.be/KYUy-3j2DuM) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** Asha's booking app sends an SMS for every booking. One morning the SMS service is down, and no booking can be confirmed. WhatsApp works fine, but SMS is built into the booking code, so switching means editing that code in a hurry.

```mermaid
classDiagram
    class RentalService {
        +book(phone, car)
    }
    class Sender {
        <<protocol>>
        +send(phone, text)
    }
    RentalService --> Sender
    Sender <|.. SmsSender
    Sender <|.. WhatsAppSender
```

## The problem

In [before_dependency_inversion.py](code/before_dependency_inversion.py), `RentalService` creates its own `SmsSender`. You cannot use another sender, and you cannot test a booking without the real SMS code.

## The idea and code

**Important code should not depend on details. Both should depend on an interface.** Booking a car is the important part. How the message travels is a detail.

```python
class Sender(Protocol):
    def send(self, phone: str, text: str) -> None: ...


class RentalService:
    def __init__(self, sender: Sender) -> None:
        self._sender = sender
```

- **`Sender`** is written for the service: it lists what the service needs.
- **`SmsSender`** and **`WhatsAppSender`** are details that fit it.
- **The sender is passed in.** This is called dependency injection. The main block chooses the real one.
- **In a test**, pass a small fake that only remembers what was sent.

**Why "inversion"?** Before, the service depended on the SMS code. Now the SMS code must fit an interface that belongs to the service. The arrow points the other way.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_dependency_inversion.py
python -m pytest tests
```

Full code: [after_dependency_inversion.py](code/after_dependency_inversion.py) · Practice: [interview practice](interview.md) · [SOLID questions and answers](../qa.md)

## When not to use it

Use simple and stable code directly, such as `list`, `math` or your own small classes. An interface helps when the detail is slow, outside your control, or likely to be swapped.

## Common mistakes

- Passing in an `SmsSender` by type. That is injection, but the service is still tied to SMS.
- Copying a library's method names into your interface. Write what your code needs, and adapt the library to it.
- Creating the real objects in many places. Build them once, where the app starts.

## Summary

1. Depend on an interface, not on a detail.
2. Receive the object, do not create it inside.
3. Choose the real objects in one place.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[dependency_inversion_advanced.py](code/dependency_inversion_advanced.py) covers:

1. inversion and injection, and how they differ
2. adapters for outside libraries
3. one place to build the objects
4. time as a dependency
5. a fallback sender
6. when not to use it

## References

- [Inversion of Control Containers and the Dependency Injection pattern, by Martin Fowler](https://martinfowler.com/articles/injection.html)
- [`typing.Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol)

---

[← Interface segregation](../04-interface-segregation/README.md) · [All SOLID topics](../README.md)
