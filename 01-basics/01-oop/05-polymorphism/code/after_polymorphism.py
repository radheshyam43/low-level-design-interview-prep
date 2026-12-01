class Offer:
    def discount(self, total: int) -> int:
        return 0

    def message(self) -> str:
        return "No offer"


class FlatOffer(Offer):
    def __init__(self, amount: int) -> None:
        self.amount = amount

    def discount(self, total: int) -> int:
        return min(self.amount, total)

    def message(self) -> str:
        return f"Flat {self.amount} off"


class PercentOffer(Offer):
    def __init__(self, percent: int) -> None:
        self.percent = percent

    def discount(self, total: int) -> int:
        return total * self.percent // 100

    def message(self) -> str:
        return f"{self.percent}% off"


def best_offer(offers: list[Offer], total: int) -> Offer:
    return max(offers, key=lambda offer: offer.discount(total), default=Offer())


if __name__ == "__main__":
    offers: list[Offer] = [FlatOffer(50), PercentOffer(20)]
    for total in [100, 400]:
        offer = best_offer(offers, total)
        print(total, offer.message(), offer.discount(total))
