import gc

import pytest
from observer_advanced import (
    Car,
    CarDamaged,
    CarefulCar,
    CarReturned,
    EventBus,
    ForgetfulCar,
    Screen,
    broken,
)


def test_stop_can_be_called_twice() -> None:
    heard: list[str] = []
    car = Car("Corolla")
    stop = car.watch(heard.append)
    car.give_back()
    stop()
    stop()
    car.give_back()
    assert heard == ["Corolla"]


def test_signing_off_during_the_news_skips_nobody() -> None:
    heard: list[str] = []
    car = Car("Corolla")

    def once(model: str) -> None:
        heard.append("once")
        stop()

    stop = car.watch(once)
    car.watch(lambda model: heard.append("second"))
    car.give_back()
    car.give_back()
    assert heard == ["once", "second", "second"]


def test_a_broken_watcher_does_not_stop_the_others() -> None:
    heard: list[str] = []
    car = CarefulCar("Corolla")
    car.watch(broken)
    car.watch(heard.append)
    with pytest.raises(ExceptionGroup) as caught:
        car.give_back()
    assert heard == ["Corolla"]
    assert isinstance(caught.value.exceptions[0], ConnectionError)


def test_a_closed_screen_is_forgotten() -> None:
    car, screen = ForgetfulCar("Corolla"), Screen()
    car.watch(screen)
    assert car.give_back() == 1
    assert screen.shown == ["Corolla"]
    del screen
    gc.collect()
    assert car.give_back() == 0


def test_bus_sends_each_event_to_its_own_handlers() -> None:
    returned: list[CarReturned] = []
    bus = EventBus()
    bus.on(CarReturned, returned.append)
    bus.publish(CarDamaged("Defender"))
    bus.publish(CarReturned("Corolla", 120))
    assert returned == [CarReturned("Corolla", 120)]
