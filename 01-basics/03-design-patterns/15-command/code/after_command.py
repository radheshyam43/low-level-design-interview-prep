from abc import ABC, abstractmethod


class Command(ABC):
    @abstractmethod
    def do(self) -> None: ...

    @abstractmethod
    def undo(self) -> None: ...


class SetPrice(Command):
    def __init__(
        self, prices: dict[str, int], car: str, new: int
    ) -> None:
        self._prices = prices
        self._car = car
        self._new = new
        self._old = 0

    def do(self) -> None:
        self._old = self._prices[self._car]
        self._prices[self._car] = self._new

    def undo(self) -> None:
        self._prices[self._car] = self._old


class History:
    def __init__(self) -> None:
        self._done: list[Command] = []

    def run(self, command: Command) -> None:
        command.do()
        self._done.append(command)  # only if do() worked

    def undo(self) -> None:
        if not self._done:
            raise ValueError("Nothing to undo")
        self._done.pop().undo()


if __name__ == "__main__":
    prices = {"Corolla": 500, "Defender": 900}
    history = History()
    history.run(SetPrice(prices, "Corolla", 50))
    print(prices["Corolla"])
    history.undo()
    print(prices["Corolla"])
