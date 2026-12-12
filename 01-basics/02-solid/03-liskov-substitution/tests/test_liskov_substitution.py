import after_liskov_substitution as after
import before_liskov_substitution as before
import pytest


def test_before_one_electric_car_stops_the_loop(capsys: pytest.CaptureFixture[str]) -> None:
    cars = [before.Car("Corolla"), before.ElectricCar("Nexon EV"), before.Car("Defender")]
    with pytest.raises(RuntimeError, match="no fuel tank"):
        before.refuel_all(cars)
    assert capsys.readouterr().out == "Corolla: tank is full\n"


def test_after_every_car_gets_ready(capsys: pytest.CaptureFixture[str]) -> None:
    after.get_all_ready(
        [after.FuelCar("Corolla"), after.ElectricCar("Nexon EV"), after.FuelCar("Defender")]
    )
    assert capsys.readouterr().out.splitlines() == [
        "Corolla: tank is full",
        "Nexon EV: battery is full",
        "Defender: tank is full",
    ]


def test_electric_car_does_not_offer_refuel() -> None:
    assert not hasattr(after.ElectricCar("Nexon EV"), "refuel")


def test_car_is_only_a_promise() -> None:
    with pytest.raises(TypeError):
        after.Car("Corolla")
