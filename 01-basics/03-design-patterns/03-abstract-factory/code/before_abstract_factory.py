class PetrolCar:
    name = "petrol car"


class ElectricCar:
    name = "electric car"


class FuelCard:
    name = "fuel card"


class ChargingCard:
    name = "charging card"


def hand_over(
    car: PetrolCar | ElectricCar, card: FuelCard | ChargingCard
) -> str:
    return f"{car.name} with {card.name}"


if __name__ == "__main__":
    print(hand_over(PetrolCar(), FuelCard()))
    # chosen separately, so nothing stops a mix that cannot work
    print(hand_over(ElectricCar(), FuelCard()))
