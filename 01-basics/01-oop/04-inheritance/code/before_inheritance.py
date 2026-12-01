class BikeRider:
    def __init__(self, name: str) -> None:
        self.name = name

    def login(self) -> str:
        return f"{self.name} is online"

    def delivery_time(self, km: int) -> int:
        return km * 3


class CycleRider:
    def __init__(self, name: str) -> None:
        self.name = name

    def login(self) -> str:
        return f"{self.name} is available"  # copied, then changed in one place only

    def delivery_time(self, km: int) -> int:
        return km * 6


if __name__ == "__main__":
    print(BikeRider("Asha").login())
    print(CycleRider("Ravi").login())
