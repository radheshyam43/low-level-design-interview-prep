import pytest
from after_abstraction import ElectricMotor, Engine, PetrolEngine, press_start


def test_press_start_works_with_each_engine() -> None:
    assert press_start(PetrolEngine(30), True) == "Petrol engine running, 30 litres left"
    assert press_start(ElectricMotor(80), True) == "Electric motor ready, 320 km range"


@pytest.mark.parametrize("engine", [PetrolEngine(0), ElectricMotor(2), ElectricMotor(150)])
def test_each_engine_checks_its_own_details(engine: Engine) -> None:
    with pytest.raises(ValueError):
        press_start(engine, True)


def test_brake_must_be_pressed() -> None:
    with pytest.raises(ValueError, match="brake"):
        press_start(PetrolEngine(30), False)


def test_new_engine_needs_no_change_in_press_start() -> None:
    class CngEngine(Engine):
        def start(self) -> str:
            return "CNG engine running"

    assert press_start(CngEngine(), True) == "CNG engine running"


def test_abstract_class_cannot_be_created() -> None:
    with pytest.raises(TypeError):
        Engine()


def test_child_must_implement_start() -> None:
    class Incomplete(Engine):
        pass

    with pytest.raises(TypeError):
        Incomplete()
