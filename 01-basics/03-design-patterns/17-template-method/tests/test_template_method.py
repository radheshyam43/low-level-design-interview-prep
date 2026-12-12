import after_template_method as after
import before_template_method as before
import pytest


def test_before_electric_cars_miss_the_test_drive() -> None:
    assert "test drive" in before.PetrolService().run()
    assert "test drive" not in before.ElectricService().run()


@pytest.mark.parametrize(
    ("service", "work"),
    [(after.PetrolService(), "change the oil"), (after.ElectricService(), "check the battery")],
)
def test_after_only_the_main_work_differs(service: after.CarService, work: str) -> None:
    assert service.run() == ["inspect", work, "test drive"]


def test_a_child_must_write_the_main_work() -> None:
    class EmptyService(after.CarService):
        pass

    with pytest.raises(TypeError, match="main_work"):
        EmptyService()
