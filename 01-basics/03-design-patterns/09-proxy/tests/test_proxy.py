import after_proxy as after
import before_proxy as before
import pytest


@pytest.fixture(autouse=True)
def nothing_loaded() -> None:
    before.loaded.clear()
    after.loaded.clear()


def test_before_every_file_is_loaded() -> None:
    photos = [before.CarPhoto("a.png"), before.CarPhoto("b.png")]
    photos[0].show()
    assert before.loaded == ["a.png", "b.png"]


def test_after_only_the_opened_photo_is_loaded() -> None:
    photos = [after.LazyPhoto("a.png"), after.LazyPhoto("b.png")]
    assert after.loaded == []
    photos[0].show()
    assert after.loaded == ["a.png"]


def test_the_file_is_loaded_once() -> None:
    photo = after.LazyPhoto("a.png")
    photo.show()
    photo.show()
    assert after.loaded == ["a.png"]


def test_both_show_the_same() -> None:
    assert after.LazyPhoto("a.png").show() == after.CarPhoto("a.png").show()
