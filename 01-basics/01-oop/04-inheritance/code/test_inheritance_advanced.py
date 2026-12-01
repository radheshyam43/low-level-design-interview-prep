import pytest
from inheritance_advanced import (
    Basket, CountingBasket, Cycle, Drone, FullStep, Human, Log, NightBikeRider, Payment,
    RatedPartner, RegistryMeta, SafeCounter, Step, Vehicle, deliver_all,
)


def test_each_level_extends_the_one_above() -> None:
    rider = NightBikeRider("Asha", "MH12")
    assert (rider.name, rider.licence) == ("Asha", "MH12")
    assert rider.pay(10) == 1000


def test_diamond_runs_each_class_once() -> None:
    assert FullStep().run() == ["log", "sms", "step"]
    assert Log().run() == ["log", "step"]


def test_inconsistent_order_is_rejected() -> None:
    with pytest.raises(TypeError):
        type("Broken", (Step, Log), {})


def test_mixins_add_abilities() -> None:
    partner = RatedPartner("Ravi")
    partner.rate(5)
    assert partner.to_dict() == {"name": "Ravi", "ratings": [5]}


def test_registry() -> None:
    assert isinstance(Vehicle.create("cycle"), Cycle)
    with pytest.raises(ValueError, match="Unknown"):
        Vehicle.create("rocket")
    with pytest.raises(ValueError, match="already"):
        type("OtherCycle", (Vehicle,), {}, kind="cycle")


def test_metaclass_registers_only_children() -> None:
    assert type(Payment) is RegistryMeta
    assert RegistryMeta.names == ["UpiPayment"]


def test_every_deliverer_can_deliver() -> None:
    assert deliver_all([Human(), Drone()]) == ["Delivered", "Delivered"]


def test_fragile_base_and_composition_fix() -> None:
    broken, safe = CountingBasket(), SafeCounter(Basket())
    broken.add_all(["Dosa", "Idli"])
    safe.add_all(["Dosa", "Idli"])
    assert (broken.count, safe.count) == (4, 2)
