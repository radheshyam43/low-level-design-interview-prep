class Wallet:
    def __init__(self) -> None:
        self._balance = 0

    @property
    def balance(self) -> int:
        return self._balance

    def add_money(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self._balance += amount

    def pay(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self._balance:
            raise ValueError("Not enough balance")
        self._balance -= amount


if __name__ == "__main__":
    wallet = Wallet()
    wallet.add_money(500)
    wallet.pay(110)
    print(wallet.balance)
    try:
        wallet.pay(1000)
    except ValueError as error:
        print(error)
