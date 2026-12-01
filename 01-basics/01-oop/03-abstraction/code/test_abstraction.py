import pytest
from abstraction import CardPayment, PaymentMethod, UpiPayment, checkout


def test_checkout_works_with_each_method():
    assert checkout(110, UpiPayment()) == "Paid 110 using UPI"
    assert checkout(110, CardPayment()) == "Paid 110 using card"


def test_new_method_needs_no_change_in_checkout():
    class CashPayment(PaymentMethod):
        def pay(self, amount):
            return f"Collect {amount} in cash"

    assert checkout(110, CashPayment()) == "Collect 110 in cash"


def test_abstract_class_cannot_be_created():
    with pytest.raises(TypeError):
        PaymentMethod()


def test_child_must_implement_pay():
    class Incomplete(PaymentMethod):
        pass

    with pytest.raises(TypeError):
        Incomplete()
