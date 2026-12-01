class Item:
    def __init__(self, name: str, price: int) -> None:
        self.name = name
        self.price = price


class Order:
    def __init__(self, customer: str) -> None:
        self.customer = customer
        self.status = "placed"


if __name__ == "__main__":
    print(Item("Dosa", 80) == Item("Dosa", 80))  # same values, still not equal
    order = Order("Asha")
    order.status = "deliverd"  # typo: nobody notices
    print(order.status == "delivered")
