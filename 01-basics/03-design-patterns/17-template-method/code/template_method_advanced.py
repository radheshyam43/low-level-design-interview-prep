"""
TEMPLATE METHOD: GO DEEPER
==========================
The parent fixes the steps, and the children fill in the parts that differ.

Read after_template_method.py first. This file answers the next questions.

Key concepts:
1. Hooks                         - optional steps with a safe default
2. Steps that must always run    - try and finally in the parent
3. The same thing with functions - composition, not inheritance

How to run:
    python template_method_advanced.py
"""

from abc import ABC, abstractmethod
from collections.abc import Callable
from typing import final


# =============================================================================
# 1. HOOKS
# =============================================================================
"""
    abstract step    every child must write it
    hook             a child may write it, and the default does nothing special

Here _needs_wash() is a question with a default answer, and _extra_steps() is
empty by default. A child overrides only what it cares about.

@final tells type checkers that run() must not be overridden. Python itself
does not stop it. The underscore says "for child classes, not for callers".
"""


class CarService(ABC):
    @final
    def run(self) -> list[str]:
        steps = ["inspect", self._main_work(), *self._extra_steps()]
        if self._needs_wash():
            steps.append("wash")
        return [*steps, "test drive"]

    @abstractmethod
    def _main_work(self) -> str: ...

    def _extra_steps(self) -> list[str]:
        return []

    def _needs_wash(self) -> bool:
        return False


class PetrolService(CarService):
    def _main_work(self) -> str:
        return "change the oil"


class OffRoadService(PetrolService):
    def _extra_steps(self) -> list[str]:
        return ["check the winch"]


class ShowroomService(PetrolService):
    def _needs_wash(self) -> bool:
        return True


def demo_hooks() -> None:
    for service in [PetrolService(), OffRoadService(), ShowroomService()]:
        print(type(service).__name__, service.run())


# =============================================================================
# 2. STEPS THAT MUST ALWAYS RUN
# =============================================================================
"""
The car is on a lift. It must come down, even if the work fails. The parent can
guarantee this once for every child.
"""


class LiftService(ABC):
    def __init__(self) -> None:
        self.log: list[str] = []

    def run(self) -> None:
        self.log.append("lift up")
        try:
            self._work()
        finally:
            self.log.append("lift down")

    @abstractmethod
    def _work(self) -> None: ...


class TyreChange(LiftService):
    def _work(self) -> None:
        self.log.append("change the tyres")


class FailedRepair(LiftService):
    def _work(self) -> None:
        raise RuntimeError("a part is missing")


def demo_always_run() -> None:
    repair = FailedRepair()
    try:
        repair.run()
    except RuntimeError as error:
        print(f"RuntimeError: {error}")
    print(repair.log)


# =============================================================================
# 3. THE SAME THING WITH FUNCTIONS
# =============================================================================
"""
If only one step differs, pass it in. The order is still written once, and no
child class is needed. This is the strategy pattern.

    template method   chosen by the class, fixed for the object's life
    function passed   chosen for each call, and easy to test

Use the template method when several steps differ together, or when a framework
asks you to fill in a class. unittest.TestCase does this with setUp().
"""


def service(main_work: Callable[[], str]) -> list[str]:
    return ["inspect", main_work(), "test drive"]


def check_battery() -> str:
    return "check the battery"


def demo_functions() -> None:
    print(service(check_battery))
    print(service(lambda: "change the oil"))


# =============================================================================
# SUMMARY
# =============================================================================
"""
KEY POINTS
1. Abstract steps are required, and hooks are optional.
2. Mark the template method with @final.
3. Let the parent guarantee the clean-up.
4. If only one step differs, pass a function.

SYNTAX TO REMEMBER
    @final
    def run(self) -> list[str]: ...

    def _needs_wash(self) -> bool:
        return False  # a hook: children may change it
"""


if __name__ == "__main__":
    demos = [
        ("1. Hooks", demo_hooks),
        ("2. Steps that must always run", demo_always_run),
        ("3. The same thing with functions", demo_functions),
    ]
    for title, demo in demos:
        print(f"\n{'=' * 40}\n{title}\n{'=' * 40}")
        demo()
