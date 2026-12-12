from abc import ABC, abstractmethod


class Staff(ABC):
    @abstractmethod
    def rent_out(self, car: str) -> str: ...

    @abstractmethod
    def repair(self, car: str) -> str: ...


class FrontDesk(Staff):
    def rent_out(self, car: str) -> str:
        return f"{car} rented out"

    # forced to write this, only because Staff asks for it
    def repair(self, car: str) -> str:
        raise NotImplementedError("the front desk cannot repair cars")


def send_to_workshop(staff: Staff, car: str) -> str:
    return staff.repair(car)


if __name__ == "__main__":
    try:
        # FrontDesk is a Staff, so nothing warns us before this runs
        print(send_to_workshop(FrontDesk(), "Corolla"))
    except NotImplementedError as error:
        print(f"NotImplementedError: {error}")
