class Order:
    def __init__(self, customer):
        self.customer = customer
        self.items = []

    def add_item(self, name, price):
        self.items.append((name, price))

    def total(self):
        return sum(price for _, price in self.items)


if __name__ == "__main__":
    asha = Order("Asha")
    ravi = Order("Ravi")
    asha.add_item("Dosa", 80)
    asha.add_item("Coffee", 30)
    ravi.add_item("Idli", 50)
    print(asha.customer, asha.total())
    print(ravi.customer, ravi.total())
