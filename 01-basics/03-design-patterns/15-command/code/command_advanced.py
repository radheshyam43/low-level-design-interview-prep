"""
COMMAND: GO DEEPER
==================
An action as an object: keep it, undo it, repeat it, or run it later.

Read after_command.py first. This file answers the next questions.

Key concepts:
1. Undo and redo        - two lists
2. Many commands as one - all of them work, or none
3. Run it later         - a queue of commands
4. Commands as data     - save them, and send them to another program

How to run:
    python command_advanced.py
"""

from collections import deque
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Protocol


# =============================================================================
# 1. UNDO AND REDO
# =============================================================================
"""
undo() moves a command from "done" to "undone", and redo() moves it back.

A new command clears the undone list. After a new change, the old future no
longer makes sense. Every text editor works in this way.
"""


class Command(Protocol):
    def do(self) -> None: ...

    def undo(self) -> None: ...


@dataclass
class ChangePrice:
    prices: dict[str, int]
    car: str
    new: int
    _old: int = field(default=0, init=False)

    def do(self) -> None:
        self._old = self.prices[self.car]
        self.prices[self.car] = self.new

    def undo(self) -> None:
        self.prices[self.car] = self._old


class Editor:
    def __init__(self, limit: int = 100) -> None:
        # with a limit, the oldest command is dropped when the list is full
        self._done: deque[Command] = deque(maxlen=limit)
        self._undone: list[Command] = []

    def run(self, command: Command) -> None:
        command.do()
        self._done.append(command)
        self._undone.clear()

    def undo(self) -> bool:
        if not self._done:
            return False
        command = self._done.pop()
        command.undo()
        self._undone.append(command)
        return True

    def redo(self) -> bool:
        if not self._undone:
            return False
        command = self._undone.pop()
        command.do()
        self._done.append(command)
        return True


def demo_undo_redo() -> None:
    prices, editor = {"Corolla": 500}, Editor()
    editor.run(ChangePrice(prices, "Corolla", 550))
    editor.undo()
    print(prices["Corolla"])
    editor.redo()
    print(prices["Corolla"])


# =============================================================================
# 2. MANY COMMANDS AS ONE
# =============================================================================
"""
"Raise all prices" is several commands, but one undo for the user. A group of
commands is also a command.

If the third one fails, the first two are undone, in reverse order. Reverse
order matters when two commands change the same thing.
"""


class Together:
    def __init__(self, commands: list[Command]) -> None:
        self._commands = list(commands)

    def do(self) -> None:
        done: list[Command] = []
        try:
            for command in self._commands:
                command.do()
                done.append(command)
        except Exception:
            for command in reversed(done):
                command.undo()
            raise

    def undo(self) -> None:
        for command in reversed(self._commands):
            command.undo()


def demo_together() -> None:
    prices, editor = {"Corolla": 500, "Defender": 900}, Editor()
    editor.run(Together([ChangePrice(prices, car, prices[car] + 50) for car in prices]))
    print(prices)
    editor.undo()
    print(prices)
    try:
        broken = Together([ChangePrice(prices, "Corolla", 1), ChangePrice(prices, "Boat", 1)])
        editor.run(broken)
    except KeyError as error:
        print(f"KeyError: {error}, and the Corolla is still {prices['Corolla']}")


# =============================================================================
# 3. RUN IT LATER
# =============================================================================
"""
The one who asks and the one who runs do not have to meet. The app adds jobs to
a queue, and a worker runs them when it has time.

If there is no undo, a function is enough as a command.
"""


class JobQueue:
    def __init__(self) -> None:
        self._jobs: deque[Callable[[], None]] = deque()

    def add(self, job: Callable[[], None]) -> None:
        self._jobs.append(job)

    def run_all(self) -> int:
        count = 0
        while self._jobs:
            self._jobs.popleft()()  # take the oldest job, and call it
            count += 1
        return count


def demo_queue() -> None:
    queue = JobQueue()
    for car in ["Corolla", "Defender"]:
        # car=car saves the value now. Without it, both jobs would see "Defender".
        queue.add(lambda car=car: print(f"wash the {car}"))
    print("the desk is free again")
    print(queue.run_all(), "jobs done")


# =============================================================================
# 4. COMMANDS AS DATA
# =============================================================================
"""
A function cannot be stored in a database. If commands must survive a restart,
make them plain data, and keep the code that runs them separate.

The same list is also an audit log: who changed what. Running it again from the
start gives the current prices.
"""


@dataclass(frozen=True)
class PriceChanged:
    by: str
    car: str
    new: int


def apply_all(changes: list[PriceChanged], start: dict[str, int]) -> dict[str, int]:
    prices = dict(start)
    for change in changes:
        prices[change.car] = change.new
    return prices


def demo_data() -> None:
    log = [PriceChanged("Ravi", "Corolla", 50), PriceChanged("Asha", "Corolla", 550)]
    print(apply_all(log, {"Corolla": 500}))
    print([f"{change.by}: {change.new}" for change in log])


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. A new command clears the redo list.
2. Undo a group in reverse order, and undo it if one part fails.
3. Without undo, a function is enough.
4. Store commands as plain data if they must survive a restart.

SYNTAX TO REMEMBER
    self._done: deque[Command] = deque(maxlen=100)

    queue.add(lambda car=car: wash(car))
"""


if __name__ == "__main__":
    demos = [
        ("1. Undo and redo", demo_undo_redo),
        ("2. Many commands as one", demo_together),
        ("3. Run it later", demo_queue),
        ("4. Commands as data", demo_data),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
