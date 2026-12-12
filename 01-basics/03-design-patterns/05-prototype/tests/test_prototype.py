from copy import copy

import after_prototype as after
import before_prototype as before


def test_before_the_standard_package_changes_too() -> None:
    holiday = before.Package("Corolla", 3, ["gps"])
    copy(holiday).extras.append("child seat")
    assert holiday.extras == ["gps", "child seat"]


def test_after_the_standard_package_stays_the_same() -> None:
    holiday = after.Package("Corolla", 3, ["gps"])
    asha = holiday.clone()
    asha.extras.append("child seat")
    asha.days = 5
    assert holiday == after.Package("Corolla", 3, ["gps"])


def test_a_clone_is_equal_but_not_the_same_object() -> None:
    holiday = after.Package("Corolla", 3, ["gps"])
    assert holiday.clone() == holiday
    assert holiday.clone() is not holiday
