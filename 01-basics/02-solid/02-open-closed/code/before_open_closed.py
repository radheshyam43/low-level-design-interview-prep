class PriceCalculator:
    def total(self, rent: int, discount: str) -> int:
        if discount == "weekend":
            return rent - rent * 10 // 100
        if discount == "long trip":
            return rent - 200
        return rent


if __name__ == "__main__":
    prices = PriceCalculator()
    print(prices.total(1000, "weekend"))
    print(prices.total(1000, "long trip"))
    # a new offer, but nobody added an if for it: full price, no error
    print(prices.total(1000, "student"))
