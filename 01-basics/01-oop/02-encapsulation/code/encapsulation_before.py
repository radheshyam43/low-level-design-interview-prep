class Wallet:
    def __init__(self) -> None:
        self.balance = 0


if __name__ == "__main__":
    wallet = Wallet()
    wallet.balance = -500  # nobody stops this
    print(wallet.balance)
