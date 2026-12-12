import threading

import pytest
from deadlocks_and_lock_ordering_advanced import (
    RankedLock,
    SafeCar,
    UnsafeCar,
    take_both,
    waiting_in,
    with_retry,
)


def test_take_both_or_none() -> None:
    pune, mumbai = threading.Lock(), threading.Lock()
    with mumbai:
        assert not take_both(pune, mumbai)
        assert not pune.locked()
    assert take_both(pune, mumbai)
    assert pune.locked() and mumbai.locked()


def test_retry_gives_up_in_the_end() -> None:
    pune, mumbai, done = threading.Lock(), threading.Lock(), []
    with mumbai:
        assert not with_retry(pune, mumbai, lambda: done.append(1), tries=3)
    assert done == []
    assert with_retry(pune, mumbai, lambda: done.append(1), tries=1)
    assert done == [1]


def test_locks_are_opened_after_an_error() -> None:
    pune, mumbai = threading.Lock(), threading.Lock()

    def broken() -> None:
        raise LookupError

    with pytest.raises(LookupError):
        with_retry(pune, mumbai, broken)
    assert not pune.locked() and not mumbai.locked()


@pytest.mark.parametrize(("kind", "seen"), [(UnsafeCar, "stuck"), (SafeCar, "free")])
def test_listener_may_ask_the_car(kind: type[UnsafeCar], seen: str) -> None:
    answers: list[str] = []
    car = kind(listener=lambda: answers.append(car.status()))
    car.give_back()
    assert answers == [seen]


def test_wrong_order_fails_at_once() -> None:
    pune, mumbai = RankedLock("pune", 1), RankedLock("mumbai", 2)
    with pytest.raises(RuntimeError, match="Take pune before mumbai"):
        with mumbai.hold(), pune.hold():
            pass
    with pune.hold(), mumbai.hold():  # both are open again
        pass


def test_taking_the_same_ranked_lock_twice_fails() -> None:
    pune = RankedLock("pune", 1)
    with pytest.raises(RuntimeError):
        with pune.hold(), pune.hold():
            pass


def test_each_thread_has_its_own_list() -> None:
    pune, mumbai, worked = RankedLock("pune", 1), RankedLock("mumbai", 2), []

    def other_thread() -> None:
        with pune.hold():
            worked.append(True)

    with mumbai.hold():
        thread = threading.Thread(target=other_thread)
        thread.start()
        thread.join(timeout=5)
    assert worked == [True]


def test_finished_thread() -> None:
    thread = threading.Thread(target=lambda: None)
    thread.start()
    thread.join()
    assert waiting_in(thread) == "finished"
