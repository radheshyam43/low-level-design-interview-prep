prices = {"Corolla": 500, "Defender": 900}


def set_price(car: str, price: int) -> None:
    prices[car] = price  # the old price is gone


if __name__ == "__main__":
    set_price("Corolla", 50)  # a typing mistake: it should be 550
    print(prices["Corolla"])
    # undo? nothing in the program knows that it was 500
