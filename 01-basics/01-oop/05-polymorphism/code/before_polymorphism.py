def rent_cost(kind: str, days: int) -> int:
    if kind == "hatchback":
        return days * 1000
    if kind == "suv":
        return days * 1800
    return 0  # every new car type adds one more branch


def label(kind: str) -> str:
    if kind == "hatchback":
        return "Hatchback: 1000 a day"
    return "SUV: 1800 a day"  # wrong for any new car type


if __name__ == "__main__":
    print(rent_cost("hatchback", 3), label("hatchback"))
    print(rent_cost("electric", 3), label("electric"))
