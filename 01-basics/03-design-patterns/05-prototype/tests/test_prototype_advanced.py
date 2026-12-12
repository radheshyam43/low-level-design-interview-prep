from copy import copy, deepcopy
from dataclasses import replace

import pytest
from prototype_advanced import Booking, Offer, Package, PackageShelf, Photo


def test_shallow_shares_and_deep_does_not() -> None:
    old = Package("Corolla", ["gps"])
    shallow, deep = copy(old), deepcopy(old)
    old.extras.append("child seat")
    assert shallow.extras == ["gps", "child seat"]
    assert deep.extras == ["gps"]


def test_clone_has_a_new_id_and_shares_the_photo() -> None:
    first = Booking("Corolla", Photo(b"picture"), ["gps"])
    second = first.clone()
    assert first.id != second.id
    assert first.photo is second.photo
    second.extras.append("child seat")
    assert first.extras == ["gps"]


def test_shelf_is_safe_from_both_sides() -> None:
    shelf, original = PackageShelf(), Package("Corolla", ["gps"])
    shelf.add("holiday", original)
    original.extras.append("roof box")
    shelf.get("holiday").extras.append("child seat")
    assert shelf.get("holiday").extras == ["gps"]


def test_shelf_reports_an_unknown_name() -> None:
    with pytest.raises(LookupError):
        PackageShelf().get("holiday")


def test_replace_leaves_the_original() -> None:
    holiday = Offer("Corolla", 3, ("gps",))
    assert replace(holiday, days=5) == Offer("Corolla", 5, ("gps",))
    assert holiday.days == 3
