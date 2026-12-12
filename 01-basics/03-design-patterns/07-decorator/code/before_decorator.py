class Rental:
    def cost(self) -> int:
        return 1000


class RentalWithGps(Rental):
    def cost(self) -> int:
        return 1100


class RentalWithSeat(Rental):
    def cost(self) -> int:
        return 1150


class RentalWithGpsAndSeat(Rental):  # one class for every mix
    def cost(self) -> int:
        return 1250


if __name__ == "__main__":
    print(RentalWithGpsAndSeat().cost())
    # the GPS price went up to 200, but only one class was changed
    RentalWithGps.cost = lambda self: 1200
    print(RentalWithGps().cost(), RentalWithGpsAndSeat().cost())
