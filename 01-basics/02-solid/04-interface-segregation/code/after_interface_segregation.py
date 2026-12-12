from typing import Protocol


class RentsOut(Protocol):
    def rent_out(self, car: str) -> str: ...


class Repairs(Protocol):
    def repair(self, car: str) -> str: ...


class FrontDesk:
    def rent_out(self, car: str) -> str:
        return f"{car} rented out"


class Mechanic:
    def repair(self, car: str) -> str:
        return f"{car} repaired"


class BranchOwner:  # a small branch: one person does both
    def rent_out(self, car: str) -> str:
        return f"{car} rented out by the owner"

    def repair(self, car: str) -> str:
        return f"{car} repaired by the owner"


def serve_customer(staff: RentsOut, car: str) -> str:
    return staff.rent_out(car)


def send_to_workshop(staff: Repairs, car: str) -> str:
    return staff.repair(car)


if __name__ == "__main__":
    print(serve_customer(FrontDesk(), "Corolla"))
    print(send_to_workshop(Mechanic(), "Corolla"))
    owner = BranchOwner()
    print(serve_customer(owner, "Defender"))
    print(send_to_workshop(owner, "Defender"))
