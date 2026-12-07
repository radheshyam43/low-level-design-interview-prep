class Engine:
    def __init__(self, kind: str, km_per_percent: int) -> None:
        self.kind = kind
        # km for each percent of a full tank or battery
        self.km_per_percent = km_per_percent


class Car:
    def __init__(self, model: str, engine: Engine) -> None:
        self.model = model
        self.engine = engine
        self.km = 0

    def swap_engine(self, engine: Engine) -> None:
        self.engine = engine

    def range_km(self, percent_full: int) -> int:
        return percent_full * self.engine.km_per_percent


if __name__ == "__main__":
    corolla = Car("Corolla", Engine("petrol", 6))
    corolla.km = 45_000
    print(corolla.range_km(40))
    corolla.swap_engine(Engine("electric", 4))
    print(corolla.range_km(40), corolla.km)
