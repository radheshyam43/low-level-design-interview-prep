# Bridge

**Video:** [Bridge in Python](https://youtu.be/4ocJhzdiUS0) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** the company sends two kinds of messages, reminders and receipts, by SMS and by WhatsApp. That is four classes. Then email arrives, and someone must write each message again. They write the reminder, forget the receipt, and email customers never get one.

```mermaid
classDiagram
    class Message {
        <<abstract>>
        -_channel
        +send(name)
        +text(name)*
    }
    class Channel {
        <<abstract>>
        +deliver(text)*
    }
    Message o-- Channel
    Message <|-- Reminder
    Message <|-- Receipt
    Channel <|-- Sms
    Channel <|-- WhatsApp
    Channel <|-- Email
```

## The problem

In [before_bridge.py](code/before_bridge.py), each message and channel pair is its own class. The number of classes multiplies, and `ReceiptEmail` was never written.

## The idea and code

**When two things vary on their own, make two small class families and connect them.** One object holds the other.

```python
class Message(ABC):
    def __init__(self, channel: Channel) -> None:
        self._channel = channel

    @abstractmethod
    def text(self, name: str) -> str: ...

    def send(self, name: str) -> str:
        return self._channel.deliver(self.text(name))
```

- **`Message`** decides what to say: `Reminder` or `Receipt`.
- **`Channel`** decides how it travels: `Sms`, `WhatsApp` or `Email`.
- **The bridge** is the `_channel` field, which connects the two families.
- Two messages and three channels are 5 classes, not 6. With 5 and 5, it is 10 and not 25.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_bridge.py
python -m pytest tests
```

Full code: [after_bridge.py](code/after_bridge.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

If only one side varies, use a simple interface or the [Strategy](../12-strategy/README.md) pattern. The bridge helps when both sides grow.

## Common mistakes

- Checking the channel inside a message, such as `if isinstance(channel, Sms)`. The two sides are then tied again.
- Using inheritance for both sides, so the classes multiply again.
- Building it before the second side really varies.

## Summary

1. Two things that vary need two families.
2. Connect them with a field, not with inheritance.
3. Add to one side without touching the other.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[bridge_advanced.py](code/bridge_advanced.py) covers:

1. **Each side with its own rules** (a channel limit does not touch the messages)
2. **The shorter Python version** (functions on both sides)
3. **Bridge and its neighbours** (the purpose is different)

## References

- [Bridge in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/bridge/python/example)

---

[← Composite](../10-composite/README.md) · [All design patterns](../README.md) · [Strategy →](../12-strategy/README.md)
