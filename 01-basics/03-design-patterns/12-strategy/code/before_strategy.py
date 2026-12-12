class Rental:
    def __init__(self, plan: str) -> None:
        self.plan = plan

    def quote(self, days: int, km: int) -> int:
        if self.plan == "per km":
            return km * 12
        return days * 500

    def bill(self, days: int, km: int) -> int:
        return days * 500  # nobody added the per km plan here


if __name__ == "__main__":
    rental = Rental("per km")
    print(rental.quote(days=3, km=50))
    print(rental.bill(days=3, km=50))
