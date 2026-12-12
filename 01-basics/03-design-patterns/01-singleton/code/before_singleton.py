class Settings:
    def __init__(self) -> None:
        self.tax_percent = 5


class FrontDesk:
    def __init__(self) -> None:
        self.settings = Settings()


class Billing:
    def __init__(self) -> None:
        self.settings = Settings()  # a second copy

    def total(self, rent: int) -> int:
        return rent + rent * self.settings.tax_percent // 100


if __name__ == "__main__":
    desk, billing = FrontDesk(), Billing()
    desk.settings.tax_percent = 12
    print(billing.total(1000))  # 1050: billing never saw the new tax
