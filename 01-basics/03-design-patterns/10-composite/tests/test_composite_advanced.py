import pytest
from composite_advanced import Branch, Car, Group, add_to_first_group, draw, small_company


def test_walk_gives_every_car_in_order() -> None:
    assert [car.model for car in small_company().cars()] == ["Corolla", "Defender", "Swift"]


def test_one_car_can_be_walked_too() -> None:
    car = Car("Corolla", 15)
    assert list(car.cars()) == [car]


def test_draw_shows_the_levels() -> None:
    group = Group("West", [Group("Pune", [Car("Corolla", 15)])])
    assert list(draw(group)) == ["West", "  Pune", "    - Corolla"]


def test_loops_are_refused() -> None:
    west, pune, airport = Branch("West"), Branch("Pune"), Branch("Airport")
    west.add(pune)
    pune.add(airport)
    with pytest.raises(ValueError, match="would contain itself"):
        airport.add(west)
    with pytest.raises(ValueError, match="would contain itself"):
        west.add(west)
    assert airport.children == ()


def test_a_branch_has_one_parent() -> None:
    west, north, pune = Branch("West"), Branch("North"), Branch("Pune")
    west.add(pune)
    with pytest.raises(ValueError, match="already belongs to West"):
        north.add(pune)


def test_add_to_first_group() -> None:
    assert add_to_first_group([Car("Corolla", 15)], Branch("Pune")) is False
