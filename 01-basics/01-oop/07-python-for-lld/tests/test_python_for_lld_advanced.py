from copy import copy
from dataclasses import replace

import pytest
from python_for_lld_advanced import (
    Delivery, MemoryRepository, Order, OrderService, OrderStatus, Phone, Stock, Timer,
)


def test_deliveries_sort_by_priority_then_distance() -> None:
    first, second, third = Delivery(1, 2), Delivery(1, 8), Delivery(2, 1)
    assert sorted([third, second, first]) == [first, second, third]


def test_note_is_not_compared_and_checks_run_on_replace() -> None:
    assert Delivery(1, 2, "ring bell") == Delivery(1, 2)
    with pytest.raises(ValueError):
        replace(Delivery(1, 2), km=0)


@pytest.mark.parametrize("number", ["12345", "90000000012", "90000abcde", "९०००००००००"])
def test_bad_phone_is_rejected(number: str) -> None:
    with pytest.raises(ValueError):
        Phone(number)


def test_phone_is_masked() -> None:
    assert Phone("9000000001").masked() == "******0001"


def test_every_status_has_rules_and_final_ones_stay_final() -> None:
    for status in OrderStatus:
        assert not OrderStatus.DELIVERED.can_become(status)
        assert not OrderStatus.CANCELLED.can_become(status)
        assert not status.can_become(status)


def test_status_moves_only_through_move_to() -> None:
    order = Order(1)
    order.move_to(OrderStatus.PREPARING)
    with pytest.raises(ValueError):
        order.move_to(OrderStatus.PLACED)
    with pytest.raises(AttributeError):
        order.status = OrderStatus.DELIVERED
    assert order.status is OrderStatus.PREPARING


def test_service_with_memory_repository() -> None:
    orders: MemoryRepository[Order] = MemoryRepository()
    service = OrderService(orders)
    service.place(7)
    service.cancel(7)
    order = orders.get(7)
    assert order is not None and order.status is OrderStatus.CANCELLED
    with pytest.raises(LookupError):
        service.cancel(8)
    with pytest.raises(ValueError):
        service.place(7)


def test_stock_is_returned_only_after_failure() -> None:
    stock = Stock(1)
    with pytest.raises(RuntimeError):
        with stock.reserve():
            raise RuntimeError("payment failed")
    assert stock.count == 1
    with stock.reserve():
        pass
    assert stock.count == 0
    with pytest.raises(ValueError, match="Out of stock"):
        with stock.reserve():
            pass


def test_timer_stops_after_error() -> None:
    timer = Timer()
    with pytest.raises(RuntimeError):
        with timer:
            raise RuntimeError
    assert timer.running is False


class CopyRepository(MemoryRepository[Order]):
    """Returns copies, as a real database would."""

    def get(self, item_id: int) -> Order | None:
        order = super().get(item_id)
        return None if order is None else copy(order)


def test_cancel_is_saved() -> None:
    orders = CopyRepository()
    service = OrderService(orders)
    service.place(7)
    service.cancel(7)
    order = orders.get(7)
    assert order is not None and order.status is OrderStatus.CANCELLED


def test_save_needs_an_existing_item() -> None:
    with pytest.raises(LookupError):
        MemoryRepository[Order]().save(Order(1))
