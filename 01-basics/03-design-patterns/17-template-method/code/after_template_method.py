from abc import ABC, abstractmethod


class CarService(ABC):
    def run(self) -> list[str]:
        return [self.inspect(), self.main_work(), self.test_drive()]

    def inspect(self) -> str:
        return "inspect"

    @abstractmethod
    def main_work(self) -> str: ...

    def test_drive(self) -> str:
        return "test drive"


class PetrolService(CarService):
    def main_work(self) -> str:
        return "change the oil"


class ElectricService(CarService):
    def main_work(self) -> str:
        return "check the battery"


if __name__ == "__main__":
    print(PetrolService().run())
    print(ElectricService().run())
