from copy import copy


class Package:
    def __init__(self, car: str, days: int, extras: list[str]) -> None:
        self.car = car
        self.days = days
        self.extras = extras


if __name__ == "__main__":
    holiday = Package("Corolla", 3, ["gps"])
    asha = copy(holiday)  # a new Package, but the same extras list
    asha.extras.append("child seat")
    print(asha.extras)
    print(holiday.extras)  # the standard package changed too
