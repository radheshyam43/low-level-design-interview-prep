import after_interface_segregation as after
import before_interface_segregation as before
import pytest


def test_before_the_front_desk_is_asked_to_repair() -> None:
    with pytest.raises(NotImplementedError):
        before.send_to_workshop(before.FrontDesk(), "Corolla")


def test_before_staff_must_write_every_method() -> None:
    class Mechanic(before.Staff):
        def repair(self, car: str) -> str:
            return f"{car} repaired"

    with pytest.raises(TypeError, match="rent_out"):
        Mechanic()


def test_each_person_does_their_own_job() -> None:
    assert after.serve_customer(after.FrontDesk(), "Corolla") == "Corolla rented out"
    assert after.send_to_workshop(after.Mechanic(), "Corolla") == "Corolla repaired"


def test_the_front_desk_has_no_repair_method() -> None:
    assert not hasattr(after.FrontDesk(), "repair")


def test_one_class_can_do_both() -> None:
    owner = after.BranchOwner()
    assert after.serve_customer(owner, "Defender") == "Defender rented out by the owner"
    assert after.send_to_workshop(owner, "Defender") == "Defender repaired by the owner"
