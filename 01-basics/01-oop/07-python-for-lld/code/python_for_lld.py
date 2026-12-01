from dataclasses import dataclass, field
from enum import Enum
from typing import Protocol


class OrderStatus(Enum):
    PLACED = "placed"
    PREPARING = "preparing"
    DELIVERED = "delivered"


@dataclass(frozen=True)
class Item:
    name: str
    price: int


class Notifier(Protocol):
    def send(self, message: str) -> None: ...


@dataclass
class Order:
    customer: str
    items: list[Item] = field(default_factory=list)
    status: OrderStatus = OrderStatus.PLACED

    def move_to(self, status: OrderStatus, notifier: Notifier) -> None:
        self.status = status
        notifier.send(f"{self.customer}, your order is {status.value}")


class PrintNotifier:  # no inheritance needed: it has send()
    def send(self, message: str) -> None:
        print(message)


if __name__ == "__main__":
    print(Item("Dosa", 80) == Item("Dosa", 80))
    order = Order("Asha", [Item("Dosa", 80)])
    order.move_to(OrderStatus.DELIVERED, PrintNotifier())
    print(order)
