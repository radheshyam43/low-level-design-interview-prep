from collections.abc import Iterator


class Fleet:
    def __init__(self) -> None:
        self._cars: dict[str, str] = {}  # plate: model

    def add(self, plate: str, model: str) -> None:
        self._cars[plate] = model

    def __iter__(self) -> Iterator[str]:
        yield from self._cars.values()


def report(fleet: Fleet) -> list[str]:
    return [car.upper() for car in fleet]


if __name__ == "__main__":
    fleet = Fleet()
    fleet.add("KA01", "Corolla")
    fleet.add("KA02", "Defender")
    print(report(fleet))
    print("Corolla" in fleet)
    print(sorted(fleet, reverse=True))
