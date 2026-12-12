import threading

from singleton_advanced import (
    BillingDesk,
    BookingNumbers,
    RentalSettings,
    ResettingSettings,
    get_settings,
)


def test_init_resets_the_values() -> None:
    settings = ResettingSettings()
    settings.tax_percent = 12
    assert ResettingSettings() is settings
    assert settings.tax_percent == 5


def test_cached_function_returns_one_object() -> None:
    assert get_settings() is get_settings()
    assert RentalSettings() is not RentalSettings()


def test_threads_get_different_numbers() -> None:
    numbers: list[int] = []
    threads = [
        threading.Thread(target=lambda: numbers.append(BookingNumbers().next()))
        for _ in range(50)
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert len(set(numbers)) == 50


def test_settings_can_be_passed_in() -> None:
    assert BillingDesk(RentalSettings(tax_percent=0)).total(1000) == 1000
    assert BillingDesk(RentalSettings()).total(1000) == 1050
