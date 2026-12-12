import pytest
from single_responsibility_advanced import (
    Billing,
    MemoryRentalRepository,
    PriceRules,
    Rental,
    RentalDesk,
    Trip,
    Workshop,
    late_fee,
    parse_days,
    short_invoice,
)


class FakeSender:
    def __init__(self) -> None:
        self.sent: list[tuple[str, str]] = []

    def send(self, phone: str, text: str) -> None:
        self.sent.append((phone, text))


RENTAL = Rental(1, "9000000001", days=2, rate=500)


@pytest.mark.parametrize(("hours", "charged", "used"), [(24, 1, 1.0), (30, 2, 1.25)])
def test_billing_and_workshop_have_their_own_rules(hours: int, charged: int, used: float) -> None:
    trip = Trip(hours)
    assert Billing().days_to_charge(trip) == charged
    assert Workshop().days_used(trip) == used


def test_repository_finds_what_it_stored() -> None:
    rentals = MemoryRentalRepository()
    rentals.add(RENTAL)
    assert rentals.get(1) == RENTAL
    with pytest.raises(LookupError):
        rentals.get(2)


def test_desk_saves_and_sends() -> None:
    rentals, sender = MemoryRentalRepository(), FakeSender()
    RentalDesk(rentals, short_invoice, sender).confirm(RENTAL)
    assert rentals.get(1) == RENTAL
    assert sender.sent == [("9000000001", "Rental 1, total 1000")]


def test_no_message_when_saving_fails() -> None:
    rentals, sender = MemoryRentalRepository(), FakeSender()
    rentals.add(RENTAL)
    with pytest.raises(ValueError, match="already exists"):
        RentalDesk(rentals, short_invoice, sender).confirm(RENTAL)
    assert sender.sent == []


def test_late_fee_and_parsing() -> None:
    assert late_fee(2, rate=500) == 1500
    assert parse_days("3") == 3
    with pytest.raises(ValueError, match="negative"):
        parse_days("-1")


def test_price_rules_agree() -> None:
    prices = PriceRules(rate=500, tax_percent=5)
    assert (prices.rent(2), prices.tax(2), prices.total(2)) == (1000, 50, 1050)
