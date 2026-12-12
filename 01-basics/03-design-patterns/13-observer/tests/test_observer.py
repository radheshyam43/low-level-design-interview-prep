import after_observer as after
import before_observer as before


def test_before_the_website_is_forgotten() -> None:
    screen, website = before.OfficeScreen(), before.Website()
    before.Car("Corolla", screen).give_back()
    assert (screen.free, website.free) == (["Corolla"], [])


def test_after_every_watcher_is_told() -> None:
    one, two = after.Website(), after.Website()
    car = after.Car("Corolla")
    car.watch(one)
    car.watch(two)
    car.give_back()
    assert one.free == two.free == ["Corolla"]


def test_no_news_after_signing_off() -> None:
    website = after.Website()
    car = after.Car("Corolla")
    car.watch(website)
    car.stop_watching(website)
    car.give_back()
    assert website.free == []


def test_a_car_without_watchers_is_fine() -> None:
    after.Car("Corolla").give_back()
