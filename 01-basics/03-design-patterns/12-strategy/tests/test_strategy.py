import after_strategy as after
import before_strategy as before
import pytest

TRIP = after.Trip(days=3, km=50)


def test_before_quote_and_bill_differ() -> None:
    rental = before.Rental("per km")
    assert rental.quote(days=3, km=50) == 600
    assert rental.bill(days=3, km=50) == 1500


@pytest.mark.parametrize(("plan", "price"), [(after.PerDay(), 1500), (after.PerKm(), 600)])
def test_after_quote_and_bill_agree(plan: after.PricingPlan, price: int) -> None:
    rental = after.Rental(plan)
    assert rental.quote(TRIP) == rental.bill(TRIP) == price


def test_plan_can_change() -> None:
    rental = after.Rental(after.PerKm())
    rental.change_plan(after.PerDay())
    assert rental.bill(TRIP) == 1500
