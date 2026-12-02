from abc import ABC, abstractmethod


class Engine(ABC):
    @abstractmethod
    def start(self) -> str:
        """Start and return a message. Raise ValueError if it cannot start."""


class PetrolEngine(Engine):
    def __init__(self, fuel_litres: int) -> None:
        self._fuel_litres = fuel_litres

    def start(self) -> str:
        self._check_fuel()
        return f"Petrol engine running, {self._fuel_litres} litres left"

    def _check_fuel(self) -> None:
        if self._fuel_litres < 1:
            raise ValueError("Tank is empty")


class ElectricMotor(Engine):
    def __init__(self, battery_percent: int) -> None:
        self._battery_percent = battery_percent

    def start(self) -> str:
        self._check_battery()
        return f"Electric motor ready, {self._range_km()} km range"

    def _check_battery(self) -> None:
        if not 0 <= self._battery_percent <= 100:
            raise ValueError("Invalid battery level")
        if self._battery_percent < 5:
            raise ValueError("Battery too low")

    def _range_km(self) -> int:
        return self._battery_percent * 4


# press_start is the entry point, so the shared safety rule lives here once.
# abstraction_advanced.py moves it into the parent class instead.
def press_start(engine: Engine, brake_pressed: bool) -> str:
    if not brake_pressed:
        raise ValueError("Press the brake to start")
    return engine.start()


if __name__ == "__main__":
    print(press_start(PetrolEngine(30), brake_pressed=True))
    print(press_start(ElectricMotor(80), brake_pressed=True))
    try:
        Engine()
    except TypeError:
        print("Cannot create Engine directly")
