class Settings:
    _instance: "Settings | None" = None
    tax_percent: int

    def __new__(cls) -> "Settings":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.tax_percent = 5
        return cls._instance


class FrontDesk:
    def __init__(self) -> None:
        self.settings = Settings()


class Billing:
    def __init__(self) -> None:
        self.settings = Settings()  # the same object

    def total(self, rent: int) -> int:
        return rent + rent * self.settings.tax_percent // 100


if __name__ == "__main__":
    desk, billing = FrontDesk(), Billing()
    desk.settings.tax_percent = 12
    print(billing.total(1000))
    print(Settings() is Settings())
