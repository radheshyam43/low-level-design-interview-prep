class FuelCheck:
    def charge(self, litres_missing: int) -> int:
        return litres_missing * 100


class DamageCheck:
    def charge(self, damaged: bool) -> int:
        return 2000 if damaged else 0


class Deposit:
    def refund(self, charges: int) -> int:
        return max(5000 - charges, 0)


def front_desk(litres_missing: int, damaged: bool) -> int:
    charges = FuelCheck().charge(litres_missing)
    charges += DamageCheck().charge(damaged)
    return Deposit().refund(charges)


def mobile_app(litres_missing: int, damaged: bool) -> int:
    # forgot the damage check
    charges = FuelCheck().charge(litres_missing)
    return Deposit().refund(charges)


if __name__ == "__main__":
    print(front_desk(litres_missing=5, damaged=True))
    print(mobile_app(litres_missing=5, damaged=True))
