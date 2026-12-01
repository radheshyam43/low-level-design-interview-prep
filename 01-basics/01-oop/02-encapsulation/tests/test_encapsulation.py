import pytest
from after_encapsulation import Wallet


def test_add_and_pay() -> None:
    wallet = Wallet()
    wallet.add_money(500)
    wallet.pay(110)
    assert wallet.balance == 390


def test_failed_payment_leaves_balance_unchanged() -> None:
    wallet = Wallet()
    wallet.add_money(100)
    with pytest.raises(ValueError):
        wallet.pay(101)
    assert wallet.balance == 100


@pytest.mark.parametrize("amount", [0, -1])
def test_amount_must_be_positive(amount: int) -> None:
    wallet = Wallet()
    with pytest.raises(ValueError):
        wallet.add_money(amount)
    with pytest.raises(ValueError):
        wallet.pay(amount)


def test_balance_cannot_be_assigned() -> None:
    with pytest.raises(AttributeError):
        Wallet().balance = -500
