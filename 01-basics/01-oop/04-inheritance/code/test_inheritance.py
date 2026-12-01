from inheritance import BikeRider, CycleRider, DeliveryPartner


def test_child_inherits_login(capsys):
    BikeRider("Asha").login()
    assert capsys.readouterr().out == "Asha is online\n"


def test_bike_uses_parent_time():
    assert BikeRider("Asha").delivery_time(4) == 12


def test_cycle_overrides_parent_time():
    assert CycleRider("Ravi").delivery_time(4) == 24


def test_riders_are_delivery_partners():
    assert isinstance(BikeRider("Asha"), DeliveryPartner)
    assert isinstance(CycleRider("Ravi"), DeliveryPartner)
