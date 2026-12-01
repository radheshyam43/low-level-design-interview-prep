class DeliveryPartner:
    def __init__(self, name: str) -> None:
        self.name = name
        self.deliveries = 0


class CycleRider(DeliveryPartner):
    def delivery_time(self, km: int) -> int:
        return km * 6


class BikeRider(DeliveryPartner):
    def delivery_time(self, km: int) -> int:
        return km * 3


if __name__ == "__main__":
    ravi = CycleRider("Ravi")
    ravi.deliveries = 5
    ravi = BikeRider("Ravi")  # switching vehicle means a new object
    print(ravi.deliveries)  # his 5 deliveries are lost
