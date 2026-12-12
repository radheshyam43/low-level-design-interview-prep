from copy import deepcopy
from dataclasses import dataclass, field


@dataclass
class Package:
    car: str
    days: int
    extras: list[str] = field(default_factory=list)

    def clone(self) -> "Package":
        return deepcopy(self)


if __name__ == "__main__":
    holiday = Package("Corolla", 3, ["gps"])
    asha = holiday.clone()
    asha.extras.append("child seat")
    print(asha.extras)
    print(holiday.extras)
