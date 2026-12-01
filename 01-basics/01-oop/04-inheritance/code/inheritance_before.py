class BikeRider:
    def __init__(self, name):
        self.name = name

    def login(self):
        print(f"{self.name} is online")

    def delivery_time(self, km):
        return km * 3


class CycleRider:
    def __init__(self, name):
        self.name = name

    def login(self):
        print(f"{self.name} is online")

    def delivery_time(self, km):
        return km * 6
