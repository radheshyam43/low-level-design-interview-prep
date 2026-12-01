import pytest
from class_and_object_advanced import (
    Bill, Cart, Checkout, City, Customer, Dish, GiftOrder, Location, Order, Receipt, SharedCart,
    SmsSender,
)


def test_city_objects_are_reused() -> None:
    assert City("Pune") is City("Pune")
    assert City("Pune") is not City("Delhi")


def test_shared_list_trap_and_fix() -> None:
    assert SharedCart().items is SharedCart().items
    assert Cart().items is not Cart().items


def test_class_method_works_for_child() -> None:
    order = GiftOrder.from_text("Ravi:1500")
    assert type(order) is GiftOrder
    assert order.is_large()
    assert not Order.is_valid_total(0)


def test_value_object_and_entity_equality() -> None:
    assert Dish("Dosa", 80) == Dish("Dosa", 80)
    assert Dish("Dosa", 80) != Dish("Dosa", 90)
    assert len({Dish("Dosa", 80), Dish("Dosa", 80)}) == 1
    assert Dish("Dosa", 80) != "Dosa"


def test_renamed_customer_is_still_found_in_a_set() -> None:
    customer = Customer(1, "Asha")
    customers = {customer}
    customer.name = "Asha Rao"
    assert Customer(1, "Asha") in customers


def test_text_forms() -> None:
    receipt = Receipt("Asha", 110)
    assert str(receipt) == "Asha paid Rs 110"
    assert repr(receipt) == "Receipt(customer='Asha', total=110)"


def test_slots_reject_new_attributes() -> None:
    with pytest.raises(AttributeError):
        Location(18.5, 73.8).city = "Pune"


def test_small_classes_can_be_tested_alone() -> None:
    assert Bill(110).final_price() == 150
    assert SmsSender().send("9000000001", "hi") == "To 9000000001: hi"


def test_checkout_runs_the_steps() -> None:
    text = Checkout(SmsSender()).place(Bill(110), "9000000001")
    assert text == "To 9000000001: order placed for Rs 150"
