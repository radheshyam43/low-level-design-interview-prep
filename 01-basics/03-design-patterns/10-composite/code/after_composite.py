from abc import ABC, abstractmethod


class FleetItem(ABC):
    @abstractmethod
    def car_count(self) -> int: ...


class Car(FleetItem):
    def __init__(self, model: str) -> None:
        self.model = model

    def car_count(self) -> int:
        return 1


class Group(FleetItem):
    def __init__(self, name: str, items: list[FleetItem]) -> None:
        self.name = name
        self._items = list(items)

    def add(self, item: FleetItem) -> None:
        self._items.append(item)

    def car_count(self) -> int:
        return sum(item.car_count() for item in self._items)


if __name__ == "__main__":
    pune = Group("Pune", [Car("Corolla"), Car("Defender")])
    mumbai = Group("Mumbai", [Car("Swift"), Car("Nexon EV")])
    west = Group("West", [pune, mumbai])
    company = Group("Company", [west, Car("Owner's car")])
    print(west.car_count())
    print(company.car_count())
