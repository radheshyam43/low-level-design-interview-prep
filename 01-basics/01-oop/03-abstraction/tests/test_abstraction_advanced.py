import pytest
from abstraction_advanced import (
    BadTracker, Bank, CanTrack, CardPayment, CashPayment, LibraryTracker, NetBanking, NoLabel,
    RetryPayment, TemporaryPaymentError, UpiPayment, cancel_order,
)


def test_template_method_runs_shared_and_own_checks() -> None:
    assert CashPayment().pay(110) == "Paid 110 by Cash (collect at door)"
    with pytest.raises(ValueError, match="positive"):
        CashPayment().pay(0)
    with pytest.raises(ValueError, match="UPI"):
        UpiPayment("asha").pay(110)


def test_missing_abstract_property_fails() -> None:
    with pytest.raises(TypeError):
        NoLabel()


def test_cancel_uses_refund_only_when_supported() -> None:
    assert cancel_order(110, CardPayment()) == "Refunded 110 to card"
    assert cancel_order(110, CashPayment()) == "Add 110 to wallet"


def test_runtime_protocol_checks_only_the_name() -> None:
    assert isinstance(LibraryTracker(), CanTrack)
    assert isinstance(BadTracker(), CanTrack)
    assert not isinstance(object(), CanTrack)


def test_bank_error_is_converted_and_kept_as_cause() -> None:
    with pytest.raises(TemporaryPaymentError) as caught:
        NetBanking(Bank(failures=1)).pay("k", 110)
    assert isinstance(caught.value.__cause__, TimeoutError)


def test_retry_succeeds_and_charges_once() -> None:
    bank = Bank(failures=2)
    payment = RetryPayment(NetBanking(bank))
    assert payment.pay("k", 110) == "Paid 110"
    assert bank.total_charged == 110


def test_retry_gives_up() -> None:
    bank = Bank(failures=5)
    with pytest.raises(TemporaryPaymentError):
        RetryPayment(NetBanking(bank), tries=3).pay("k", 110)
    assert bank.failures == 2  # exactly three tries


def test_tries_must_be_at_least_one() -> None:
    with pytest.raises(ValueError):
        RetryPayment(NetBanking(Bank()), tries=0)
