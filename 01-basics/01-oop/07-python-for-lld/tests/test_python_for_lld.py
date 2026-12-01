from dataclasses import FrozenInstanceError

import pytest
from after_python_for_lld import Item, Order, OrderStatus


class FakeNotifier:
    def __init__(self) -> None:
        self.messages: list[str] = []

    def send(self, message: str) -> None:
        self.messages.append(message)


def test_items_compare_by_value() -> None:
    assert Item("Dosa", 80) == Item("Dosa", 80)


def test_item_cannot_be_changed() -> None:
    with pytest.raises(FrozenInstanceError):
        Item("Dosa", 80).price = 0


def test_orders_do_not_share_items() -> None:
    first, second = Order("Asha"), Order("Ravi")
    first.items.append(Item("Dosa", 80))
    assert second.items == []


def test_move_to_updates_status_and_notifies() -> None:
    order, notifier = Order("Asha"), FakeNotifier()
    order.move_to(OrderStatus.DELIVERED, notifier)
    assert order.status is OrderStatus.DELIVERED
    assert notifier.messages == ["Asha, your order is delivered"]


def test_wrong_status_name_fails() -> None:
    with pytest.raises(AttributeError):
        OrderStatus.DELIVERD
