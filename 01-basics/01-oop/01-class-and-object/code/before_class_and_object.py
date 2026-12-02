def add_item(order: dict, name: str, price: int) -> None:
    order["items"].append((name, price))


def total(order: dict) -> int:
    return sum(price for _, price in order["items"])


if __name__ == "__main__":
    asha = {"customer": "Asha", "items": []}
    add_item(asha, "Dosa", 80)
    print(asha["customer"], total(asha))

    ravi = {"customer": "Ravi"}  # someone forgot "items" here...
    try:
        print(ravi["customer"], total(ravi))  # ...and it fails only now
    except KeyError as error:
        print(f"KeyError: {error}")
