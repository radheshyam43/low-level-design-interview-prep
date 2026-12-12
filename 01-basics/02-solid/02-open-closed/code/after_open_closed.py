from abc import ABC, abstractmethod


class Discount(ABC):
    @abstractmethod
    def amount(self, rent: int) -> int: ...


class WeekendDiscount(Discount):
    def amount(self, rent: int) -> int:
        return rent * 10 // 100


class LongTripDiscount(Discount):
    def amount(self, rent: int) -> int:
        return min(200, rent)


class PriceCalculator:
    def total(self, rent: int, discount: Discount) -> int:
        return rent - discount.amount(rent)


# the new offer: a new class, and nothing above was edited
class StudentDiscount(Discount):
    def amount(self, rent: int) -> int:
        return rent * 15 // 100


if __name__ == "__main__":
    prices = PriceCalculator()
    discounts = [WeekendDiscount(), LongTripDiscount(), StudentDiscount()]
    for discount in discounts:
        print(prices.total(1000, discount))
