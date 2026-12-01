class DeliveryPartner:
    def __init__(self, name: str) -> None:
        self.name = name

    def login(self) -> str:
        return f"{self.name} is online"

    def delivery_time(self, km: int) -> int:
        return km * 3


class BikeRider(DeliveryPartner):
    pass


class CycleRider(DeliveryPartner):
    def delivery_time(self, km: int) -> int:
        return super().delivery_time(km) * 2


if __name__ == "__main__":
    for rider in [BikeRider("Asha"), CycleRider("Ravi")]:
        print(rider.login())
        print(rider.delivery_time(4), "minutes")
