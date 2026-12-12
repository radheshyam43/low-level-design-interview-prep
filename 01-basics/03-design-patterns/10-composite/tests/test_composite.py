import after_composite as after
import before_composite as before


def test_before_a_new_level_gives_a_wrong_count() -> None:
    pune, mumbai = ["Corolla", "Defender"], ["Swift", "Nexon EV"]
    assert before.car_count([pune, mumbai]) == 4
    assert before.car_count([[pune, mumbai]]) == 2


def test_after_any_depth_works() -> None:
    group: after.FleetItem = after.Car("Corolla")
    for level in range(5):
        group = after.Group(f"level {level}", [group, after.Car("Swift")])
    assert group.car_count() == 6


def test_an_empty_group_has_no_cars() -> None:
    assert after.Group("Delhi", []).car_count() == 0


def test_a_car_and_a_group_can_sit_together() -> None:
    company = after.Group("Company", [after.Car("Corolla")])
    company.add(after.Group("Pune", [after.Car("Defender"), after.Car("Swift")]))
    assert company.car_count() == 3
