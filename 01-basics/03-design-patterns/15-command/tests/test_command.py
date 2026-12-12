import pytest
from after_command import History, SetPrice


def test_undo_goes_back_step_by_step() -> None:
    prices, history = {"Corolla": 500}, History()
    history.run(SetPrice(prices, "Corolla", 550))
    history.run(SetPrice(prices, "Corolla", 50))
    history.undo()
    assert prices == {"Corolla": 550}
    history.undo()
    assert prices == {"Corolla": 500}


def test_old_price_is_read_when_the_command_runs() -> None:
    prices, history = {"Corolla": 500}, History()
    command = SetPrice(prices, "Corolla", 50)
    prices["Corolla"] = 600
    history.run(command)
    history.undo()
    assert prices == {"Corolla": 600}


def test_a_failed_command_is_not_remembered() -> None:
    history = History()
    with pytest.raises(KeyError):
        history.run(SetPrice({}, "Corolla", 50))
    with pytest.raises(ValueError, match="Nothing to undo"):
        history.undo()


def test_before_the_old_price_is_gone(monkeypatch: pytest.MonkeyPatch) -> None:
    import before_command as before

    monkeypatch.setattr(before, "prices", {"Corolla": 500})
    before.set_price("Corolla", 50)
    assert 500 not in before.prices.values()
