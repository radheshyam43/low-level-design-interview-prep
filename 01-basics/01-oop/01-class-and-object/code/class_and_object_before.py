order = {"customer": "Asha", "items": []}


def add_item(order: dict, name: str, price: int) -> None:
    order["items"].append((name, price))


def total(order: dict) -> int:
    return sum(price for _, price in order["items"])


if __name__ == "__main__":
    add_item(order, "Dosa", 80)
    order["item"] = []  # typo: Python silently creates a new key
    print(total(order))
