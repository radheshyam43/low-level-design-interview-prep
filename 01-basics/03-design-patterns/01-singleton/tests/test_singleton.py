import after_singleton as after
import before_singleton as before
import pytest


@pytest.fixture(autouse=True)
def fresh_settings(monkeypatch: pytest.MonkeyPatch) -> None:
    # a singleton keeps its values between tests, so start each test without one
    monkeypatch.setattr(after.Settings, "_instance", None)


def test_before_billing_misses_the_new_tax() -> None:
    desk, billing = before.FrontDesk(), before.Billing()
    desk.settings.tax_percent = 12
    assert billing.total(1000) == 1050


def test_after_everyone_sees_the_new_tax() -> None:
    desk, billing = after.FrontDesk(), after.Billing()
    desk.settings.tax_percent = 12
    assert billing.total(1000) == 1120


def test_there_is_only_one_object() -> None:
    assert after.Settings() is after.Settings()


def test_a_second_call_does_not_reset_the_values() -> None:
    after.Settings().tax_percent = 12
    assert after.Settings().tax_percent == 12
