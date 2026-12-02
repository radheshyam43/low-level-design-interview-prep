def drive(car: dict, km: int) -> None:
    car["km"] += km


def describe(car: dict) -> str:
    return f"{car['brand']} {car['model']}, {car['km']} km"


if __name__ == "__main__":
    asha_car = {"brand": "Toyota", "model": "Corolla", "km": 0}
    drive(asha_car, 120)
    print(describe(asha_car))

    ravi_car = {"brand": "Land Rover", "model": "Defender"}  # someone forgot "km" here...
    try:
        drive(ravi_car, 40)  # ...and it fails only now
    except KeyError as error:
        print(f"KeyError: {error}")
