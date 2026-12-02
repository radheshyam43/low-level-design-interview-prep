import pytest
from after_abstraction import CardPayment, PaymentMethod, UpiPayment, checkout


def test_checkout_works_with_each_method() -> None:
    assert checkout(110, UpiPayment("asha@bank")) == "Paid 110 from asha@bank"
    assert checkout(110, CardPayment("0000000000001234")) == "Paid 110 from card ending 1234"


@pytest.mark.parametrize("method", [UpiPayment("asha"), CardPayment("1234"), CardPayment("a" * 16)])
def test_each_method_checks_its_own_details(method: PaymentMethod) -> None:
    with pytest.raises(ValueError):
        checkout(110, method)


@pytest.mark.parametrize("amount", [0, -1])
def test_amount_must_be_positive(amount: int) -> None:
    with pytest.raises(ValueError):
        checkout(amount, UpiPayment("asha@bank"))


def test_new_method_needs_no_change_in_checkout() -> None:
    class CashPayment(PaymentMethod):
        def pay(self, amount: int) -> str:
            return f"Collect {amount} in cash"

    assert checkout(110, CashPayment()) == "Collect 110 in cash"


def test_abstract_class_cannot_be_created() -> None:
    with pytest.raises(TypeError):
        PaymentMethod()


def test_child_must_implement_pay() -> None:
    class Incomplete(PaymentMethod):
        pass

    with pytest.raises(TypeError):
        Incomplete()
