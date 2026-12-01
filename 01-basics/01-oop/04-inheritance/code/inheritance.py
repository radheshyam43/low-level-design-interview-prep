class DeliveryPartner:
    def __init__(self, name):
        self.name = name

    def login(self):
        print(f"{self.name} is online")

    def delivery_time(self, km):
        return km * 3


class BikeRider(DeliveryPartner):
    pass


class CycleRider(DeliveryPartner):
    def delivery_time(self, km):
        return super().delivery_time(km) * 2


if __name__ == "__main__":
    for rider in [BikeRider("Asha"), CycleRider("Ravi")]:
        rider.login()
        print(rider.delivery_time(4), "minutes")
