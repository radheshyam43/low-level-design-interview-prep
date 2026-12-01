from dataclasses import dataclass


@dataclass(frozen=True)
class Vehicle:
    name: str
    minutes_per_km: int


class DeliveryPartner:
    def __init__(self, name: str, vehicle: Vehicle) -> None:
        self.name = name
        self.vehicle = vehicle
        self.deliveries = 0

    def switch_to(self, vehicle: Vehicle) -> None:
        self.vehicle = vehicle

    def delivery_time(self, km: int) -> int:
        return km * self.vehicle.minutes_per_km


if __name__ == "__main__":
    ravi = DeliveryPartner("Ravi", Vehicle("cycle", 6))
    ravi.deliveries = 5
    print(ravi.delivery_time(4))
    ravi.switch_to(Vehicle("bike", 3))
    print(ravi.delivery_time(4), ravi.deliveries)
