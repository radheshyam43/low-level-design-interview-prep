from after_class_and_object import Order


def test_new_order_is_empty() -> None:
    assert Order("Asha").total() == 0


def test_total_adds_all_items() -> None:
    order = Order("Asha")
    order.add_item("Dosa", 80)
    order.add_item("Coffee", 30)
    assert order.total() == 110


def test_each_object_has_its_own_items() -> None:
    asha, ravi = Order("Asha"), Order("Ravi")
    asha.add_item("Dosa", 80)
    assert ravi.items == []
