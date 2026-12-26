# State

**Video:** [State in Python](https://youtu.be/EYFk9x3k21Q) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** a booking moves through steps: booked, picked up, returned. A customer picks up the Defender, drives away, and then presses "cancel" in the app. The app gives the full money back, while the car is already on the highway.

```mermaid
classDiagram
    class Booking {
        -_state
        +status
        +pick_up()
        +cancel()
        +give_back()
    }
    class BookingState {
        +pick_up()
        +cancel()
        +give_back()
    }
    Booking o-- BookingState
    BookingState <|-- Booked
    BookingState <|-- PickedUp
    BookingState <|-- Returned
    BookingState <|-- Cancelled
```

## The problem

In [before_state.py](code/before_state.py), every method must check the status with its own `if`. `cancel()` checks for "returned" and forgets "picked up", so it refunds a car that is already out.

## The idea and code

**Give each state its own class, with only the actions that make sense there.** The object passes each action to its current state.

```python
class BookingState:
    name = ""

    def pick_up(self) -> "BookingState":
        raise ValueError(f"Cannot pick up: {self.name}")

    def cancel(self) -> "BookingState":
        raise ValueError(f"Cannot cancel: {self.name}")


class Booked(BookingState):
    name = "booked"

    def pick_up(self) -> BookingState:
        return PickedUp()

    def cancel(self) -> BookingState:
        return Cancelled()
```

- **`BookingState`** refuses every action. That is the safe default.
- **`Booked`** allows two actions, and returns the next state for each.
- **`PickedUp`** does not mention `cancel()`, so it is refused. Nobody has to remember the check.
- **`Booking`** only passes the action on, and keeps the new state.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_state.py
python -m pytest tests
```

Full code: [after_state.py](code/after_state.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

If a status only limits which moves are allowed, a table of allowed moves is shorter, as in [Python for LLD](../../01-oop/07-python-for-lld/README.md). Use state classes when each state also behaves differently.

## Common mistakes

- Checking the state from outside, such as `if booking.state == "booked"`, before each call.
- Allowing everything by default, and then blocking some actions. A forgotten case is then allowed.
- Changing the state before the work is done. If the work fails, the state is wrong.

## Summary

1. One class per state.
2. Each state allows its own actions and gives the next state.
3. Refuse everything else by default.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[state_advanced.py](code/state_advanced.py) covers:

1. **A table or classes?** (choose by what differs between the states)
2. **States that do work** (here the classes earn their place)
3. **Save and load** (store the name, not the object)
4. **Two actions at once** (check and change under one lock)

## References

- [State in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/state/python/example)

---

[← Observer](../13-observer/README.md) · [All design patterns](../README.md) · [Command →](../15-command/README.md)
