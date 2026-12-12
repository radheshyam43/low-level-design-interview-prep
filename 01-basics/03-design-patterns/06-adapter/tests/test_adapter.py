import after_adapter as after
import before_adapter as before


def test_before_the_customer_pays_too_little() -> None:
    assert before.checkout(before.QuickPay(), 1500)["charged"] == "15.00 rupees"


def test_after_rupees_become_paise() -> None:
    quickpay = after.QuickPay()
    assert after.checkout(after.QuickPayAdapter(quickpay), 1500) == "Paid, reference QP1"
    assert quickpay.paise_received == 150_000


def test_checkout_works_with_any_payment() -> None:
    class Cash:
        def pay(self, rupees: int) -> str:
            return f"CASH-{rupees}"

    assert after.checkout(Cash(), 200) == "Paid, reference CASH-200"
