import after_iterator as after
import before_iterator as before
import pytest


@pytest.fixture
def fleet() -> after.Fleet:
    fleet = after.Fleet()
    fleet.add("KA01", "Corolla")
    fleet.add("KA02", "Defender")
    return fleet


def test_before_the_report_breaks_with_the_storage() -> None:
    with pytest.raises(KeyError):
        before.report(before.Fleet())


def test_after_the_report_does_not_know_the_storage(fleet: after.Fleet) -> None:
    assert after.report(fleet) == ["COROLLA", "DEFENDER"]


def test_every_loop_starts_again(fleet: after.Fleet) -> None:
    assert list(fleet) == list(fleet) == ["Corolla", "Defender"]


def test_two_loops_at_once(fleet: after.Fleet) -> None:
    assert len([(a, b) for a in fleet for b in fleet]) == 4


def test_the_usual_tools_work(fleet: after.Fleet) -> None:
    assert "Corolla" in fleet
    assert sorted(fleet, reverse=True) == ["Defender", "Corolla"]
    assert list(after.Fleet()) == []
