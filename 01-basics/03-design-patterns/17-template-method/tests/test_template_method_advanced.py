import pytest
from template_method_advanced import (
    FailedRepair,
    OffRoadService,
    PetrolService,
    ShowroomService,
    TyreChange,
    check_battery,
    service,
)


def test_hooks_have_a_default() -> None:
    assert PetrolService().run() == ["inspect", "change the oil", "test drive"]


def test_hooks_can_add_or_skip() -> None:
    assert "check the winch" in OffRoadService().run()
    assert "wash" in ShowroomService().run()


def test_the_lift_always_comes_down() -> None:
    good, bad = TyreChange(), FailedRepair()
    good.run()
    with pytest.raises(RuntimeError):
        bad.run()
    assert good.log == ["lift up", "change the tyres", "lift down"]
    assert bad.log == ["lift up", "lift down"]


def test_a_function_can_fill_the_step() -> None:
    assert service(check_battery) == ["inspect", "check the battery", "test drive"]
