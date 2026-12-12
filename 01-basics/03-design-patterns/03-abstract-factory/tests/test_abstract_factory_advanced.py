import pytest
from abstract_factory_advanced import (
    HYBRID,
    ElectricTaggedKit,
    PetrolTaggedKit,
    open_counter,
)


def test_counter_uses_one_family() -> None:
    assert open_counter("petrol").serve() == "petrol car: Paid 300 by fuel card"
    assert open_counter("electric").serve() == "electric car: Paid 300 by charging card"


def test_unknown_family() -> None:
    with pytest.raises(ValueError, match="Unknown branch type"):
        open_counter("steam")


def test_a_kit_can_be_an_object() -> None:
    assert HYBRID.make_car().name == "hybrid car"
    assert HYBRID.make_card().name == "fuel and charging card"


def test_new_product_has_a_default() -> None:
    assert PetrolTaggedKit().make_toll_tag() == "standard toll tag"
    assert ElectricTaggedKit().make_toll_tag() == "free toll tag"
    assert ElectricTaggedKit().make_car().name == "electric car"
