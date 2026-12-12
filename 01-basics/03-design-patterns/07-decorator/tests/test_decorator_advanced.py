from collections.abc import Callable

import pytest
from decorator_advanced import (
    Base,
    Insurance,
    RememberedRoutes,
    RouteFinder,
    TenPercentOff,
    book,
    retry,
)


def test_order_changes_the_price() -> None:
    assert TenPercentOff(Insurance(Base())).cost() == 1080
    assert Insurance(TenPercentOff(Base())).cost() == 1100


def test_each_route_is_found_once() -> None:
    finder = RouteFinder()
    routes = RememberedRoutes(finder)
    assert [routes.km("Pune", "Mumbai") for _ in range(3)] == [150, 150, 150]
    routes.km("Mumbai", "Pune")
    assert finder.calls == 2


def test_wraps_keeps_the_name(capsys: pytest.CaptureFixture[str]) -> None:
    assert book("Corolla") == "Corolla booked"
    assert book.__name__ == "book"
    assert capsys.readouterr().out == "start book\nend book\n"


def failing(error: Exception) -> tuple[list[int], Callable[[], None]]:
    calls: list[int] = []

    @retry(times=3)
    def work() -> None:
        calls.append(1)
        raise error

    return calls, work


def test_retry_gives_up_after_the_last_try() -> None:
    calls, work = failing(ConnectionError("down"))
    with pytest.raises(ConnectionError):
        work()
    assert len(calls) == 3


def test_retry_does_not_repeat_a_bug() -> None:
    calls, work = failing(ValueError("bug"))
    with pytest.raises(ValueError):
        work()
    assert len(calls) == 1


def test_retry_needs_at_least_one_try() -> None:
    with pytest.raises(ValueError):
        retry(times=0)
