import pytest
from abstraction_advanced import (
    BadTracker, Bank, CanTrack, DieselEngine, ElectricMotor, LibraryTracker, NetBanking, NoLabel,
    PlugInHybrid, RetryPayment, TemporaryPaymentError, park_overnight,
)


def test_template_method_runs_shared_and_own_checks() -> None:
    assert DieselEngine().start(True) == "Diesel started (glow plugs warmed)"
    with pytest.raises(ValueError, match="brake"):
        DieselEngine().start(False)
    with pytest.raises(ValueError, match="Battery"):
        ElectricMotor(2).start(True)


@pytest.mark.parametrize("percent", [-1, 101, 150])
def test_impossible_battery_level_is_rejected(percent: int) -> None:
    with pytest.raises(ValueError, match="Invalid battery"):
        ElectricMotor(percent).start(True)


def test_missing_abstract_property_fails() -> None:
    with pytest.raises(TypeError):
        NoLabel()


def test_charging_is_used_only_when_supported() -> None:
    assert park_overnight(PlugInHybrid()) == "Charged for 8 hours"
    assert park_overnight(DieselEngine()) == "Parked, no charging"


def test_runtime_protocol_checks_only_the_name() -> None:
    assert isinstance(LibraryTracker(), CanTrack)
    assert isinstance(BadTracker(), CanTrack)
    assert not isinstance(object(), CanTrack)


def test_bank_error_is_converted_and_kept_as_cause() -> None:
    with pytest.raises(TemporaryPaymentError) as caught:
        NetBanking(Bank(failures=1)).pay("k", 4500)
    assert isinstance(caught.value.__cause__, TimeoutError)


def test_retry_succeeds_and_charges_once() -> None:
    bank = Bank(failures=2)
    payment = RetryPayment(NetBanking(bank))
    assert payment.pay("k", 4500) == "Paid 4500"
    assert bank.total_charged == 4500


def test_retry_gives_up() -> None:
    bank = Bank(failures=5)
    with pytest.raises(TemporaryPaymentError):
        RetryPayment(NetBanking(bank), tries=3).pay("k", 4500)
    assert bank.failures == 2  # exactly three tries


def test_tries_must_be_at_least_one() -> None:
    with pytest.raises(ValueError):
        RetryPayment(NetBanking(Bank()), tries=0)
