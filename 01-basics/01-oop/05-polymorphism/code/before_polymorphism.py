def discount(kind: str, total: int) -> int:
    if kind == "flat":
        return min(50, total)
    if kind == "percent":
        return total * 20 // 100
    return 0  # every new offer adds one more branch


def message(kind: str) -> str:
    if kind == "flat":
        return "Flat 50 off"
    return "20% off"  # wrong for any new offer


if __name__ == "__main__":
    print(discount("flat", 400), message("flat"))
    print(discount("free_delivery", 400), message("free_delivery"))
