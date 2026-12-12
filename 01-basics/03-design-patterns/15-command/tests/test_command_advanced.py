import pytest
from command_advanced import (
    ChangePrice,
    Editor,
    JobQueue,
    PriceChanged,
    Together,
    apply_all,
)


def test_undo_redo_and_a_new_change() -> None:
    prices, editor = {"Corolla": 500}, Editor()
    editor.run(ChangePrice(prices, "Corolla", 550))
    assert editor.undo() and prices["Corolla"] == 500
    assert editor.redo() and prices["Corolla"] == 550
    editor.undo()
    editor.run(ChangePrice(prices, "Corolla", 600))
    assert editor.redo() is False
    assert prices["Corolla"] == 600


def test_nothing_to_undo() -> None:
    assert Editor().undo() is False


def test_old_commands_are_dropped() -> None:
    prices, editor = {"Corolla": 0}, Editor(limit=2)
    for price in (1, 2, 3):
        editor.run(ChangePrice(prices, "Corolla", price))
    assert [editor.undo() for _ in range(3)] == [True, True, False]
    assert prices["Corolla"] == 1


def test_group_is_undone_in_reverse() -> None:
    prices = {"Corolla": 500}
    group = Together([ChangePrice(prices, "Corolla", 1), ChangePrice(prices, "Corolla", 2)])
    group.do()
    assert prices == {"Corolla": 2}
    group.undo()
    assert prices == {"Corolla": 500}


def test_failed_group_changes_nothing() -> None:
    prices, editor = {"Corolla": 500}, Editor()
    with pytest.raises(KeyError):
        editor.run(
            Together([ChangePrice(prices, "Corolla", 1), ChangePrice(prices, "Boat", 1)])
        )
    assert prices == {"Corolla": 500}
    assert editor.undo() is False


def test_jobs_run_in_order_and_once() -> None:
    queue, done = JobQueue(), []
    queue.add(lambda: done.append("wash"))
    queue.add(lambda: done.append("fuel"))
    assert done == []
    assert (queue.run_all(), queue.run_all()) == (2, 0)
    assert done == ["wash", "fuel"]


def test_running_the_log_gives_the_prices() -> None:
    start = {"Corolla": 500}
    log = [PriceChanged("Ravi", "Corolla", 50), PriceChanged("Asha", "Corolla", 550)]
    assert apply_all(log, start) == {"Corolla": 550}
    assert start == {"Corolla": 500}
