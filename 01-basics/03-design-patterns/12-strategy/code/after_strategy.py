from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Trip:
    days: int
    km: int


class PricingPlan(ABC):
    @abstractmethod
    def price(self, trip: Trip) -> int: ...


class PerDay(PricingPlan):
    def price(self, trip: Trip) -> int:
        return trip.days * 500


class PerKm(PricingPlan):
    def price(self, trip: Trip) -> int:
        return trip.km * 12


class Rental:
    def __init__(self, plan: PricingPlan) -> None:
        self._plan = plan

    def change_plan(self, plan: PricingPlan) -> None:
        self._plan = plan

    def quote(self, trip: Trip) -> int:
        return self._plan.price(trip)

    def bill(self, trip: Trip) -> int:
        return self._plan.price(trip)


if __name__ == "__main__":
    trip = Trip(days=3, km=50)
    rental = Rental(PerKm())
    print(rental.quote(trip), rental.bill(trip))
    rental.change_plan(PerDay())
    print(rental.quote(trip), rental.bill(trip))
