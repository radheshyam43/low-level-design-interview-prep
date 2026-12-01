from after_inheritance import BikeRider, CycleRider, DeliveryPartner


def test_children_inherit_login() -> None:
    assert BikeRider("Asha").login() == "Asha is online"
    assert CycleRider("Ravi").login() == "Ravi is online"


def test_bike_uses_parent_time() -> None:
    assert BikeRider("Asha").delivery_time(4) == 12


def test_cycle_overrides_parent_time() -> None:
    assert CycleRider("Ravi").delivery_time(4) == 24


def test_riders_are_delivery_partners() -> None:
    assert isinstance(BikeRider("Asha"), DeliveryPartner)
    assert isinstance(CycleRider("Ravi"), DeliveryPartner)
