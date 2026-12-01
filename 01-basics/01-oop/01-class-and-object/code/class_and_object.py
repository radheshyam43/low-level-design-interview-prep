class Order:
    def __init__(self, customer: str) -> None:
        self.customer = customer
        self.items: list[tuple[str, int]] = []

    def add_item(self, name: str, price: int) -> None:
        self.items.append((name, price))

    def total(self) -> int:
        return sum(price for _, price in self.items)


if __name__ == "__main__":
    asha = Order("Asha")
    ravi = Order("Ravi")
    asha.add_item("Dosa", 80)
    asha.add_item("Coffee", 30)
    ravi.add_item("Idli", 50)
    print(asha.customer, asha.total())
    print(ravi.customer, ravi.total())
