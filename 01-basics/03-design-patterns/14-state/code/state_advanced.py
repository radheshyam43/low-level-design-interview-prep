"""
STATE: GO DEEPER
================
An object behaves differently as it moves from one state to the next.

Read after_state.py first. This file answers the next questions.

Key concepts:
1. A table or classes? - choose by what differs between the states
2. States that do work - here the classes earn their place
3. Save and load       - store the name, not the object
4. Two actions at once - check and change under one lock

How to run:
    python state_advanced.py
"""

import threading
from enum import Enum


# =============================================================================
# 1. A TABLE OR CLASSES?
# =============================================================================
"""
    a table      the states differ only in which moves are allowed
    classes      the states also do different work

The table below has the same rules as after_state.py, in a few lines. The key
is the current state and the action. A missing key means "not allowed".

Start with the table. Move to classes when the actions need real code.
"""


class Status(Enum):
    BOOKED = "booked"
    PICKED_UP = "picked up"
    RETURNED = "returned"
    CANCELLED = "cancelled"


NEXT: dict[tuple[Status, str], Status] = {
    (Status.BOOKED, "pick up"): Status.PICKED_UP,
    (Status.BOOKED, "cancel"): Status.CANCELLED,
    (Status.PICKED_UP, "give back"): Status.RETURNED,
}


def next_status(status: Status, action: str) -> Status:
    if (status, action) not in NEXT:
        raise ValueError(f"Cannot {action}: {status.value}")
    return NEXT[status, action]


def demo_table() -> None:
    status = next_status(Status.BOOKED, "pick up")
    print(status.value)
    try:
        next_status(status, "cancel")
    except ValueError as error:
        print(f"ValueError: {error}")


# =============================================================================
# 2. STATES THAT DO WORK
# =============================================================================
"""
The refund depends on the state: all the money before pickup, nothing after
it. Each state has its own rule, and refund() needs no if chain.

The states below have no data of their own, so one object of each is enough,
and all rentals can share it.
"""


class RentalState:
    name = ""

    def start(self) -> "RentalState":
        raise ValueError(f"Cannot start: {self.name}")

    def refund(self, paid: int) -> int:
        return 0

    def late_fee(self, hours: int) -> int:
        return 0


class Waiting(RentalState):
    name = "waiting"

    def start(self) -> RentalState:
        return ON_THE_ROAD

    def refund(self, paid: int) -> int:
        return paid


class OnTheRoad(RentalState):
    name = "on the road"

    def late_fee(self, hours: int) -> int:
        return hours * 100


WAITING, ON_THE_ROAD = Waiting(), OnTheRoad()


class Rental:
    def __init__(self, paid: int) -> None:
        self._paid = paid
        self._state: RentalState = WAITING

    def start(self) -> None:
        self._state = self._state.start()

    def refund(self) -> int:
        return self._state.refund(self._paid)

    def late_fee(self, hours: int) -> int:
        return self._state.late_fee(hours)


def demo_states_that_work() -> None:
    rental = Rental(paid=1500)
    print(rental.refund(), rental.late_fee(2))
    rental.start()
    print(rental.refund(), rental.late_fee(2))


# =============================================================================
# 3. SAVE AND LOAD
# =============================================================================
"""
A database row holds text. Save the status value, and turn it back into the
Enum when you read the row. An unknown text fails at once.

With state classes, keep a dict from each name to its class.
"""


def to_row(booking_id: int, status: Status) -> dict[str, object]:
    return {"id": booking_id, "status": status.value}


def from_row(row: dict[str, object]) -> Status:
    return Status(row["status"])


def demo_save_and_load() -> None:
    row = to_row(7, Status.PICKED_UP)
    print(row)
    print(from_row(row))
    try:
        from_row({"id": 8, "status": "flying"})
    except ValueError as error:
        print(f"ValueError: {error}")


# =============================================================================
# 4. TWO ACTIONS AT ONCE
# =============================================================================
"""
A customer cancels in the app while the desk hands over the keys. Both see
"booked", and both continue. The check and the change must be one step.

In one process, use a lock. With a database, let it check the old status:

    UPDATE bookings SET status = 'cancelled'
    WHERE id = 7 AND status = 'booked'

If no row changed, someone else was first.
"""


class SafeBooking:
    def __init__(self) -> None:
        self._status = Status.BOOKED
        self._lock = threading.Lock()

    @property
    def status(self) -> Status:
        return self._status

    def do(self, action: str) -> None:
        with self._lock:
            self._status = next_status(self._status, action)


def demo_two_actions() -> None:
    booking = SafeBooking()
    results: list[str] = []

    def attempt(action: str) -> None:
        try:
            booking.do(action)
            results.append("worked")
        except ValueError:
            results.append("refused")

    threads = [threading.Thread(target=attempt, args=(a,)) for a in ("cancel", "pick up")]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print(sorted(results))  # one of each, whichever came first


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Use a table when only the allowed moves differ.
2. Use classes when the states do different work.
3. Save the state's name, and refuse unknown names.
4. Check and change the state in one step.

SYNTAX TO REMEMBER
    NEXT: dict[tuple[Status, str], Status] = {...}

    Status("picked up")  # text to Enum
"""


if __name__ == "__main__":
    demos = [
        ("1. A table or classes?", demo_table),
        ("2. States that do work", demo_states_that_work),
        ("3. Save and load", demo_save_and_load),
        ("4. Two actions at once", demo_two_actions),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
