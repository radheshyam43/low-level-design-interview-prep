from typing import Protocol


class Watcher(Protocol):
    def car_is_free(self, model: str) -> None: ...


class OfficeScreen:
    def car_is_free(self, model: str) -> None:
        print(f"screen: {model} is free")


class Website:
    def __init__(self) -> None:
        self.free: list[str] = []

    def car_is_free(self, model: str) -> None:
        self.free.append(model)


class Car:
    def __init__(self, model: str) -> None:
        self.model = model
        self._watchers: list[Watcher] = []

    def watch(self, watcher: Watcher) -> None:
        self._watchers.append(watcher)

    def stop_watching(self, watcher: Watcher) -> None:
        self._watchers.remove(watcher)

    def give_back(self) -> None:
        for watcher in self._watchers:
            watcher.car_is_free(self.model)


if __name__ == "__main__":
    website = Website()
    car = Car("Corolla")
    car.watch(OfficeScreen())
    car.watch(website)
    car.give_back()
    print("website:", website.free)
