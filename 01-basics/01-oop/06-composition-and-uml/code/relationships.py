class Customer:
    def __init__(self, name: str) -> None:
        self.name = name


class Wheel:
    def __init__(self, size: int) -> None:
        self.size = size


class ServiceCenter:
    def check(self, wheel: Wheel) -> str:
        return f"* {wheel.size} inch wheel checked"


class Car:
    def __init__(self, model: str, owner: Customer) -> None:
        self.model = model
        self.owner = owner  # association: the car knows its owner
        self._wheels = [Wheel(16) for _ in range(4)]  # composition: created and owned here

    @property
    def wheels(self) -> tuple[Wheel, ...]:
        return tuple(self._wheels)

    def service_report(self, center: ServiceCenter) -> list[str]:  # dependency: used only here
        return [center.check(wheel) for wheel in self._wheels]


class Garage:
    def __init__(self, cars: list[Car]) -> None:
        self.cars = cars  # aggregation: created outside, can outlive the garage


if __name__ == "__main__":
    car = Car("Corolla", Customer("Asha"))
    print("Owner:", car.owner.name)
    for line in car.service_report(ServiceCenter()):
        print(line)
