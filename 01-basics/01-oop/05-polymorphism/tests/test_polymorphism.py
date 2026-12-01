import pytest
from after_polymorphism import FlatOffer, Offer, PercentOffer, best_offer


@pytest.mark.parametrize(
    ("offer", "expected"), [(Offer(), 0), (FlatOffer(50), 50), (PercentOffer(20), 80)]
)
def test_same_call_gives_each_offers_own_result(offer: Offer, expected: int) -> None:
    assert offer.discount(400) == expected


def test_flat_offer_never_exceeds_total() -> None:
    assert FlatOffer(50).discount(30) == 30


def test_best_offer_depends_on_total() -> None:
    flat, percent = FlatOffer(50), PercentOffer(20)
    assert best_offer([flat, percent], 100) is flat
    assert best_offer([flat, percent], 400) is percent


def test_no_offers() -> None:
    assert best_offer([], 400).discount(400) == 0


def test_new_offer_needs_no_change_in_best_offer() -> None:
    class HalfPrice(Offer):
        def discount(self, total: int) -> int:
            return total // 2

    half = HalfPrice()
    assert best_offer([FlatOffer(50), half], 400) is half
