import pytest
from adapter_advanced import (
    CardPay,
    CardPayAdapter,
    CardPayError,
    CashAdapter,
    CashBox,
    LoggedPayment,
    OldFleetAdapter,
    OldFleetSystem,
    PaymentFailed,
    adapt_card_pay,
    service_is_due,
)


def test_library_error_becomes_our_error() -> None:
    with pytest.raises(PaymentFailed) as caught:
        CardPayAdapter(CardPay()).pay(90_000)
    assert isinstance(caught.value.__cause__, CardPayError)


def test_class_and_function_adapters_agree() -> None:
    assert CardPayAdapter(CardPay()).pay(1500) == adapt_card_pay(CardPay())(1500) == "CARD-7"


def test_the_function_adapter_translates_errors_too() -> None:
    with pytest.raises(PaymentFailed):
        adapt_card_pay(CardPay())(90_000)


def test_old_fleet_data_is_translated() -> None:
    old = OldFleetSystem()
    fleet = OldFleetAdapter(old)
    assert fleet.km("KA01") == 45_000
    old.rows["KA01"]["odo_m"] = 1_000_000
    assert not service_is_due(fleet, "KA01")


def test_cash_takes_only_whole_notes() -> None:
    assert CashAdapter(CashBox()).pay(1500) == "CASH"
    with pytest.raises(PaymentFailed):
        CashAdapter(CashBox()).pay(1550)


def test_wrapper_fits_around_an_adapter(capsys: pytest.CaptureFixture[str]) -> None:
    assert LoggedPayment(CardPayAdapter(CardPay())).pay(200) == "CARD-7"
    assert capsys.readouterr().out == "paying 200\n"
