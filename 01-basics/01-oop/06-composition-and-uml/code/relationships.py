class Customer:
    def __init__(self, name: str) -> None:
        self.name = name


class OrderLine:
    def __init__(self, dish: str, price: int) -> None:
        self.dish = dish
        self.price = price


class ReceiptPrinter:
    def print_line(self, text: str) -> str:
        return f"* {text}"


class Order:
    def __init__(self, customer: Customer) -> None:
        self.customer = customer  # association: the order knows a customer
        self._lines: list[OrderLine] = []

    def add(self, dish: str, price: int) -> None:
        self._lines.append(OrderLine(dish, price))  # composition: created and owned here

    def receipt(self, printer: ReceiptPrinter) -> list[str]:  # dependency: used only here
        return [printer.print_line(line.dish) for line in self._lines]


class Cook:
    def __init__(self, name: str) -> None:
        self.name = name


class Restaurant:
    def __init__(self, cooks: list[Cook]) -> None:
        self.cooks = cooks  # aggregation: created outside, can outlive the restaurant


if __name__ == "__main__":
    order = Order(Customer("Asha"))
    order.add("Dosa", 80)
    print(order.receipt(ReceiptPrinter()))
