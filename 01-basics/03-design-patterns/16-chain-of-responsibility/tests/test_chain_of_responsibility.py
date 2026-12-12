import pytest
from after_chain_of_responsibility import Approver
from before_chain_of_responsibility import approve


def test_before_the_request_gets_stuck() -> None:
    assert approve(20, away={"manager"}) == "Waiting for the manager..."


@pytest.fixture
def owner() -> Approver:
    return Approver("owner", 50)


@pytest.mark.parametrize(
    ("percent", "answer"),
    [
        (10, "desk approved 10%"),
        (11, "manager approved 11%"),
        (25, "manager approved 25%"),
        (50, "owner approved 50%"),
        (51, "Nobody can approve 51%"),
    ],
)
def test_after_the_first_one_who_can_answers(owner: Approver, percent: int, answer: str) -> None:
    desk = Approver("desk", 10, Approver("manager", 25, owner))
    assert desk.handle(percent) == answer


def test_after_the_manager_can_be_skipped(owner: Approver) -> None:
    assert Approver("desk", 10, owner).handle(20) == "owner approved 20%"
