import after_abstract_factory as after
import before_abstract_factory as before
import pytest


def test_before_a_wrong_mix_is_accepted() -> None:
    mixed = before.hand_over(before.ElectricCar(), before.FuelCard())
    assert mixed == "electric car with fuel card"


@pytest.mark.parametrize(
    ("kit", "text"),
    [
        (after.PetrolKit(), "petrol car with fuel card"),
        (after.ElectricKit(), "electric car with charging card"),
    ],
)
def test_after_each_kit_matches(kit: after.RentalKit, text: str) -> None:
    assert after.hand_over(kit) == text


def test_a_kit_must_make_both() -> None:
    class HalfKit(after.RentalKit):
        def make_car(self) -> after.Car:
            return after.Car("van")

    with pytest.raises(TypeError, match="make_card"):
        HalfKit()
