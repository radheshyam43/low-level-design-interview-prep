from class_and_object import Order


def test_each_object_has_its_own_items():
    asha, ravi = Order("Asha"), Order("Ravi")
    asha.add_item("Dosa", 80)
    assert asha.total() == 80
    assert ravi.total() == 0
