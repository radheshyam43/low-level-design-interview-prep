class Fleet:
    def __init__(self) -> None:
        # was a list: ["Corolla", "Defender"]
        self.cars = {"KA01": "Corolla", "KA02": "Defender"}


def report(fleet: Fleet) -> list[str]:
    # written for the list: reads the cars by position
    return [fleet.cars[i] for i in range(len(fleet.cars))]


if __name__ == "__main__":
    try:
        print(report(Fleet()))
    except KeyError as error:
        print(f"KeyError: {error}")
