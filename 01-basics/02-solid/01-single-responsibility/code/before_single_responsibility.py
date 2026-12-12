class Rental:
    def __init__(self, model: str, days: int, rate: int) -> None:
        self.model = model
        self.lines = [("Rent", days * rate), ("Insurance", 100)]

    def cost(self) -> int:
        return sum(amount for _, amount in self.lines)

    def invoice(self) -> str:
        # new layout: show the total as the last line
        self.lines.append(("Total", self.cost()))
        rows = [f"{name}: {amount}" for name, amount in self.lines]
        return "\n".join([self.model, *rows])

    def send_invoice(self, phone: str) -> str:
        return f"SMS to {phone}\n{self.invoice()}"


if __name__ == "__main__":
    rental = Rental("Corolla", days=2, rate=500)
    print(rental.cost())
    print(rental.send_invoice("9000000001"))
    # only the layout changed, but the price doubled
    print(rental.cost())
