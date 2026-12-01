from after_composition import DeliveryPartner, Vehicle
from relationships import Cook, Customer, Order, ReceiptPrinter, Restaurant


def test_switching_vehicle_keeps_the_partner() -> None:
    ravi = DeliveryPartner("Ravi", Vehicle("cycle", 6))
    ravi.deliveries = 5
    assert ravi.delivery_time(4) == 24
    ravi.switch_to(Vehicle("bike", 3))
    assert ravi.delivery_time(4) == 12
    assert ravi.deliveries == 5


def test_order_owns_its_lines() -> None:
    first, second = Order(Customer("Asha")), Order(Customer("Ravi"))
    first.add("Dosa", 80)
    assert first.receipt(ReceiptPrinter()) == ["* Dosa"]
    assert second.receipt(ReceiptPrinter()) == []


def test_cook_exists_without_the_restaurant() -> None:
    cook = Cook("Meera")
    restaurant = Restaurant([cook])
    del restaurant
    assert cook.name == "Meera"
