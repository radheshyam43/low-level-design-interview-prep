class Hatchback:
    def rent(self, days: int) -> int:
        return days * 500


class ElectricCar:
    def rent(self, days: int) -> int:
        return days * 700


def book(kind: str, days: int) -> str:
    if kind == "hatchback":
        car = Hatchback()
    elif kind == "electric":
        car = ElectricCar()
    else:
        raise ValueError(f"Unknown car: {kind}")
    return f"Booked for {car.rent(days)}"


def quote(kind: str, days: int) -> int:
    # the same chain again, but nobody added the electric car here
    if kind == "hatchback":
        return Hatchback().rent(days)
    raise ValueError(f"Unknown car: {kind}")


if __name__ == "__main__":
    print(book("electric", 2))
    try:
        print(quote("electric", 2))
    except ValueError as error:
        print(f"ValueError: {error}")
