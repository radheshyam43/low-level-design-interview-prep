import threading

import after_deadlocks_and_lock_ordering as after
import before_deadlocks_and_lock_ordering as before
import pytest


def test_before_both_moves_get_stuck(monkeypatch: pytest.MonkeyPatch) -> None:
    # each thread holds its first lock before either one asks for the second
    meet = threading.Barrier(2)
    monkeypatch.setattr(before, "prepare_papers", lambda: meet.wait(timeout=5))
    pune, mumbai = before.Branch(["Corolla"]), before.Branch(["Swift"])
    assert before.move_both_ways(pune, mumbai, wait=0.1) == 2
    assert (pune.cars, mumbai.cars) == (["Corolla"], ["Swift"])


def test_after_moves_in_both_directions_finish(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(after, "prepare_papers", lambda: None)
    pune, mumbai = after.Branch(1, ["Corolla"]), after.Branch(2, ["Swift"])

    def there_and_back(car: str, home: after.Branch, away: after.Branch) -> None:
        for _ in range(500):
            after.move(car, home, away)
            after.move(car, away, home)

    threads = [
        threading.Thread(target=there_and_back, args=("Corolla", pune, mumbai), daemon=True),
        threading.Thread(target=there_and_back, args=("Swift", mumbai, pune), daemon=True),
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=10)
    assert not any(thread.is_alive() for thread in threads)
    assert (pune.cars, mumbai.cars) == (["Corolla"], ["Swift"])


def test_the_same_branch_is_refused() -> None:
    pune = after.Branch(1, ["Corolla"])
    with pytest.raises(ValueError):
        after.move("Corolla", pune, pune)


def test_two_branches_with_one_id_are_refused() -> None:
    # without a unique id, the two directions could lock in opposite order
    pune, mumbai = after.Branch(1, ["Corolla"]), after.Branch(1, ["Swift"])
    with pytest.raises(ValueError):
        after.move("Corolla", pune, mumbai)
    assert (pune.cars, mumbai.cars) == (["Corolla"], ["Swift"])


def test_an_unknown_car_leaves_the_locks_open(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(after, "prepare_papers", lambda: None)
    pune, mumbai = after.Branch(1, []), after.Branch(2, [])
    with pytest.raises(ValueError):
        after.move("Boat", pune, mumbai)
    assert not pune.lock.locked() and not mumbai.lock.locked()
