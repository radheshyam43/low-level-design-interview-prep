from dataclasses import dataclass


@dataclass(frozen=True)
class Rental:
    model: str
    days: int
    rate: int

    def lines(self) -> list[tuple[str, int]]:
        return [("Rent", self.days * self.rate), ("Insurance", 100)]

    def cost(self) -> int:
        return sum(amount for _, amount in self.lines())


class InvoicePrinter:
    def to_text(self, rental: Rental) -> str:
        rows = [f"{name}: {amount}" for name, amount in rental.lines()]
        return "\n".join([rental.model, *rows, f"Total: {rental.cost()}"])


class InvoiceSender:
    def send(self, phone: str, text: str) -> str:
        return f"SMS to {phone}\n{text}"


if __name__ == "__main__":
    rental = Rental("Corolla", days=2, rate=500)
    print(rental.cost())
    text = InvoicePrinter().to_text(rental)
    print(InvoiceSender().send("9000000001", text))
    print(rental.cost())
